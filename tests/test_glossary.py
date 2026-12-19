"""Checks that GLOSSARY.md (issue #12) stays true to the files it cites.

Run with ``python -m unittest discover -s tests -v`` (standard library only).

Every proposed term in section 2 cites the exact lines that support it, as
``path?plain=1#L12`` or ``path?plain=1#L12-L14`` (``?plain=1`` makes GitHub
open the source view, where line anchors work). Line numbers drift when a cited
file is edited, so this test pins each citation to a phrase that must appear
inside the cited lines. When a cited file changes, fix the line numbers in
GLOSSARY.md; when the wording changes, update the phrase in ``WITNESSES``.

Checks:

1. Every local link in GLOSSARY.md points at a file that exists.
2. Every section 2 row has a unique ``term.<area>.<thing>`` ID, one
   ``upper.*`` class, and at least one citation.
3. Every citation is a line anchor inside the file, and its lines contain the
   phrase that ``WITNESSES`` records for that term and file.
4. ``WITNESSES`` covers exactly the terms in section 2, so a new row needs a
   witness and a dropped row leaves none behind.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GLOSSARY = ROOT / "GLOSSARY.md"

README = "README.md"
CONTRIBUTING = "CONTRIBUTING.md"
OBSERVATION = "research/ces-2027/public-observation.md"
ROUTE = "research/ces-2027/discovery-route.md"

# For each section 2 term: cited file -> phrase that must appear in the cited
# lines. Where a term cites one file twice, give a tuple: each citation must
# contain one of the phrases, and each phrase must be inside some citation.
WITNESSES: dict[str, dict[str, str | tuple[str, ...]]] = {
    "term.evidence.source": {
        README: "Record primary source URLs, publisher, access date",
        CONTRIBUTING: "Prefer primary sources",
    },
    "term.evidence.claim": {
        README: "the supported claim, confidence and limitations",
        OBSERVATION: "`vendor claim` = assertion without that artifact",
    },
    "term.evidence.class": {
        README: "Distinguish published claims, independent measurements and estimates",
        OBSERVATION: "Reserve `participant report` for #63-approved research",
        ROUTE: "Label them `program description`",
    },
    "term.evidence.confidence": {
        README: "confidence and limitations",
    },
    "term.status.unknown": {
        README: "Unknown means unknown",
        OBSERVATION: "Note `not observable` with the reason",
    },
    "term.time.checked_at": {
        README: "access date",
        ROUTE: "Sources checked 2026-12-05",
    },
    "term.market.research_area": {
        README: "| Product Strategy & Validation |",
    },
    "term.market.evidence_manifest": {
        CONTRIBUTING: "Use source links and evidence manifests for external artifacts",
    },
    "term.market.observation_row": {
        OBSERVATION: "`candidate | task | surface/version | date | exact action | outcome | evidence class | public locator | limits`",
    },
    "term.market.stop_record": {
        ROUTE: "`public URL | date/time checked | question | observation or documented claim | unit / version | exclusion | next owner`",
    },
    "term.market.public_observation_protocol": {
        OBSERVATION: ("Public-observation protocol only.", "Stop if the source needs personal data"),
    },
    "term.market.fieldwork_gate": {
        OBSERVATION: "#63 must accept the recruitment channel, consent text, access owner, storage location, retention/deletion rule and aggregate-release controls",
    },
    "term.market.hypothesis": {
        OBSERVATION: "| H3: present costs are hard to compare.",
    },
    "term.market.quoted_figure": {
        CONTRIBUTING: "currency and units",
        ROUTE: ("Is its unit explicit?", "without a baseline, preserve the missing baseline"),
    },
    "term.market.handoff": {
        README: "before describing a handoff as complete",
        OBSERVATION: "**Handoff:**",
    },
    "term.market.assignee": {
        README: "Issue assignees, rather than team membership, identify accepted work owners",
    },
    "term.market.research_team": {
        README: "teams/lead-maintainers-market-competitive-intelligence",
    },
    "term.market.accepted_ownership": {
        CONTRIBUTING: "accepted\noperational ownership",
    },
    "term.market.escalation_ladder": {
        CONTRIBUTING: "repository team → repository maintainer → repository lead maintainer",
    },
    "term.market.routing_snapshot": {
        CONTRIBUTING: "--max-age-seconds",
    },
}

LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
CITATION = re.compile(r"^(?P<path>[^?#]+)\?plain=1#L(?P<start>\d+)(?:-L(?P<end>\d+))?$")
TERM_ID = re.compile(r"^term\.[a-z]+\.[a-z_]+$")
UPPER = re.compile(r"^upper\.[A-Z][A-Za-z]+$")
SECTION_2 = "## 2. "


def glossary_text() -> str:
    return GLOSSARY.read_text(encoding="utf-8")


def local_targets(text: str) -> list[str]:
    """Relative link targets in ``text``, without query or anchor."""
    return [
        re.split(r"[?#]", target, maxsplit=1)[0]
        for target in LINK.findall(text)
        if not re.match(r"^[a-z][a-z0-9+.-]*:", target) and not target.startswith("#")
    ]


def split_row(line: str) -> list[str]:
    """Cells of a Markdown table row, honouring escaped pipes."""
    body = line.strip()[1:-1]
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", body)]


def section_2_rows(text: str) -> list[tuple[str, str, list[str]]]:
    """(term ID, upper class, citation targets) for each proposed term."""
    start = text.index(SECTION_2)
    end = text.find("\n## ", start + len(SECTION_2))
    rows = []
    for line in text[start : end if end != -1 else len(text)].splitlines():
        if not line.startswith("| `term."):
            continue
        cells = split_row(line)
        if len(cells) != 5:
            raise AssertionError(f"Section 2 row should have five cells: {line}")
        rows.append((cells[0].strip("`"), cells[2].strip("`"), LINK.findall(cells[4])))
    return rows


def cited_lines(target: str, root: Path) -> tuple[str, str]:
    """(path, text of the cited lines); raises AssertionError if the anchor is bad."""
    match = CITATION.match(target)
    if not match:
        raise AssertionError(f"citation is not `path?plain=1#Ln[-Lm]`: {target}")
    path = match["path"]
    file = root / path
    if not file.is_file():
        raise AssertionError(f"cited file does not exist: {target}")
    lines = file.read_text(encoding="utf-8").splitlines()
    start = int(match["start"])
    end = int(match["end"] or start)
    if not 1 <= start <= end <= len(lines):
        raise AssertionError(f"line anchor outside {path} ({len(lines)} lines): {target}")
    return path, "\n".join(lines[start - 1 : end])


def citation_problems(text: str, root: Path) -> list[str]:
    """Citations whose lines are missing or lack the term's witness phrase."""
    problems = []
    for term, _upper, targets in section_2_rows(text):
        witnesses = WITNESSES.get(term, {})
        found: dict[str, set[str]] = {}
        for target in targets:
            try:
                path, lines = cited_lines(target, root)
            except AssertionError as error:
                problems.append(f"{term}: {error}")
                continue
            phrases = witnesses.get(path)
            if phrases is None:
                problems.append(f"{term}: no witness phrase recorded for {path}")
                continue
            phrases = (phrases,) if isinstance(phrases, str) else phrases
            hits = {phrase for phrase in phrases if phrase in lines}
            if not hits:
                problems.append(f"{term}: {target} contains none of {list(phrases)!r}")
            found.setdefault(path, set()).update(hits)
        for path, phrases in sorted(witnesses.items()):
            phrases = (phrases,) if isinstance(phrases, str) else phrases
            for phrase in phrases:
                if phrase not in found.get(path, set()):
                    problems.append(f"{term}: no citation to {path} contains {phrase!r}")
    return problems


class GlossaryLinksResolve(unittest.TestCase):
    def test_every_local_link_exists(self) -> None:
        missing = [t for t in local_targets(glossary_text()) if not (ROOT / t).exists()]
        self.assertEqual(missing, [], f"GLOSSARY.md links to missing files: {missing}")


class GlossaryRowsAreWellFormed(unittest.TestCase):
    def test_rows_have_ids_classes_and_citations(self) -> None:
        rows = section_2_rows(glossary_text())
        self.assertGreater(len(rows), 0, "section 2 has no term rows")
        problems = []
        ids = [term for term, _, _ in rows]
        for term, upper, targets in rows:
            if not TERM_ID.match(term):
                problems.append(f"{term}: ID is not term.<area>.<thing>")
            if not UPPER.match(upper):
                problems.append(f"{term}: upper class {upper!r} is not one upper.* class")
            if not targets:
                problems.append(f"{term}: no citation")
        duplicates = sorted({term for term in ids if ids.count(term) > 1})
        self.assertEqual(problems, [], "\n".join(problems))
        self.assertEqual(duplicates, [], f"duplicate term IDs: {duplicates}")


class GlossaryCitationsAreExact(unittest.TestCase):
    def test_cited_lines_contain_their_witness(self) -> None:
        problems = citation_problems(glossary_text(), ROOT)
        self.assertEqual(problems, [], "Fix the line numbers in GLOSSARY.md:\n" + "\n".join(problems))

    def test_witnesses_match_section_2(self) -> None:
        terms = {term for term, _, _ in section_2_rows(glossary_text())}
        self.assertEqual(sorted(terms - set(WITNESSES)), [], "terms without a witness")
        self.assertEqual(sorted(set(WITNESSES) - terms), [], "witnesses for terms not in GLOSSARY.md")

    def test_a_shifted_line_is_caught(self) -> None:
        """A citation one line off must fail, so the check cannot pass vacuously."""
        text = glossary_text().replace(
            "README.md?plain=1#L64", "README.md?plain=1#L63", 1
        )
        self.assertNotEqual(text, glossary_text(), "fixture citation not found")
        problems = citation_problems(text, ROOT)
        self.assertTrue(
            any("term.market.handoff" in p for p in problems),
            f"shifted citation was not reported: {problems}",
        )


if __name__ == "__main__":
    unittest.main()

"""Checks that INDEX.md stays a true map of where this repository's vocabulary lives.

Run with ``python -m unittest discover -s tests -v`` (standard library only).

Three checks, one per promise the index makes (issue #11):

1. Every local link in INDEX.md points at a file that exists.
2. Every tracked file is listed in INDEX.md, unless it matches ``NOT_INDEXED``
   below, which says why it carries no vocabulary.
3. Every term the "Where vocabulary lives" table cites in backticks appears
   in the file that row links to, so a reader who follows the row finds it.
"""

from __future__ import annotations

import fnmatch
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "INDEX.md"

# Tracked files that the index deliberately leaves out, with the reason.
NOT_INDEXED = {
    "*.png": "raster images (banner, icon, social preview) hold no terms",
    "docs/images/card.svg": "generated repository card; its provenance is indexed via docs/images/.showcase.json",
    "tests/*": "tests for the repository's own checks, not vocabulary sources",
    ".gitignore": "local tooling ignores (if one is added), no terms",
}

LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
CODE = re.compile(r"`([^`]+)`")
VOCAB_SECTION = "## Where vocabulary lives on `main`"


def index_text() -> str:
    return INDEX.read_text(encoding="utf-8")


def local_targets(text: str) -> list[str]:
    """Relative link targets in ``text``, without anchors."""
    targets = []
    for target in LINK.findall(text):
        if re.match(r"^[a-z][a-z0-9+.-]*:", target) or target.startswith("#"):
            continue
        targets.append(target.split("#", 1)[0])
    return targets


def tracked_files() -> list[str]:
    try:
        out = subprocess.run(
            ["git", "ls-files"], cwd=ROOT, check=True, capture_output=True, text=True
        ).stdout
        files = [line for line in out.splitlines() if line]
        if files:
            return files
    except (OSError, subprocess.CalledProcessError):
        pass
    return sorted(
        p.relative_to(ROOT).as_posix()
        for p in ROOT.rglob("*")
        if p.is_file() and ".git" not in p.relative_to(ROOT).parts
    )


def vocab_rows(text: str) -> list[tuple[list[str], str]]:
    """(linked paths, "What lives here" cell) for each row of the vocabulary table."""
    start = text.index(VOCAB_SECTION)
    end = text.find("\n## ", start + len(VOCAB_SECTION))
    section = text[start : end if end != -1 else len(text)]
    rows = []
    for line in section.splitlines():
        if not line.startswith("| ["):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split(" | ")]
        if len(cells) != 2:
            raise AssertionError(f"Vocabulary row should have two cells: {line}")
        rows.append((local_targets(cells[0]), cells[1]))
    return rows


def cited_terms(cell: str) -> list[str]:
    """Backticked terms in a cell."""
    return CODE.findall(cell)


def unlisted_files(text: str, files: list[str]) -> list[str]:
    """Tracked files that INDEX.md neither links nor excludes in NOT_INDEXED."""
    listed = {Path(t).as_posix() for t in local_targets(text)}
    return [
        path
        for path in files
        if path not in listed and not any(fnmatch.fnmatch(path, p) for p in NOT_INDEXED)
    ]


def citation_problems(text: str, root: Path) -> list[str]:
    """Backticked terms in the vocabulary table that the row's linked files lack."""
    problems = []
    for paths, cell in vocab_rows(text):
        sources = "\n".join(
            (root / p).read_text(encoding="utf-8") for p in paths if (root / p).is_file()
        )
        for term in cited_terms(cell):
            if term not in sources:
                problems.append(f"{', '.join(paths)}: `{term}`")
    return problems


class IndexLinksResolve(unittest.TestCase):
    def test_every_local_link_exists(self) -> None:
        missing = [t for t in local_targets(index_text()) if not (ROOT / t).exists()]
        self.assertEqual(missing, [], f"INDEX.md links to missing files: {missing}")


class IndexCoversTrackedFiles(unittest.TestCase):
    def test_every_tracked_file_is_indexed_or_excluded(self) -> None:
        unlisted = unlisted_files(index_text(), tracked_files())
        self.assertEqual(
            unlisted,
            [],
            "Add these files to INDEX.md, or to NOT_INDEXED in tests/test_index.py "
            f"with the reason they hold no vocabulary: {unlisted}",
        )


class IndexCitationsAppearInSource(unittest.TestCase):
    def test_vocabulary_table_has_rows(self) -> None:
        self.assertGreater(len(vocab_rows(index_text())), 5)

    def test_cited_terms_appear_in_linked_file(self) -> None:
        problems = citation_problems(index_text(), ROOT)
        self.assertEqual(
            problems,
            [],
            "INDEX.md cites terms its linked files do not contain:\n" + "\n".join(problems),
        )


class HelperBehaviour(unittest.TestCase):
    def test_local_targets_skip_urls_and_anchors(self) -> None:
        text = "[a](README.md#about) [b](https://example.com/x) [c](#top) [d](mailto:x@y)"
        self.assertEqual(local_targets(text), ["README.md"])

    def test_vocab_rows_parse_cells(self) -> None:
        text = (
            f"{VOCAB_SECTION}\n\n| Path | What |\n| --- | --- |\n"
            "| [a.md](a.md), [b.md](b.md) | Holds `x` and `y`. |\n\n## Next\n| [c.md](c.md) | `z` |\n"
        )
        self.assertEqual(vocab_rows(text), [(["a.md", "b.md"], "Holds `x` and `y`.")])
        self.assertEqual(cited_terms("Holds `x` and `y`."), ["x", "y"])


    def test_unlisted_files_reports_new_file_and_honours_exclusions(self) -> None:
        text = "[README.md](README.md)"
        files = ["README.md", "notes/new.md", "assets/icon.png", "tests/test_x.py"]
        self.assertEqual(unlisted_files(text, files), ["notes/new.md"])

    def test_citation_problems_flags_missing_term(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.md").write_text("Defines the stop record.", encoding="utf-8")
            text = f"{VOCAB_SECTION}\n\n| [a.md](a.md) | Cites `stop record` and `observation row`. |\n"
            self.assertEqual(citation_problems(text, root), ["a.md: `observation row`"])

    def test_citation_problems_flags_missing_linked_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            text = f"{VOCAB_SECTION}\n\n| [gone.md](gone.md) | Cites `term`. |\n"
            self.assertEqual(citation_problems(text, Path(tmp)), ["gone.md: `term`"])


if __name__ == "__main__":
    unittest.main()

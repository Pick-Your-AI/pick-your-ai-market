<!-- showcase:banner:start -->
<p align="center">
  <img src="docs/images/banner.png" alt="pick-your-ai-market-research by Pick Your AI" width="100%">
</p>
<!-- showcase:banner:end -->

<!-- showcase:nav:start -->
**Pick Your AI** · [All repositories](https://github.com/Pick-Your-AI) · [Contributing](CONTRIBUTING.md) · [Security](https://github.com/Pick-Your-AI/.github/blob/main/SECURITY.md)
<!-- showcase:nav:end -->

<div align="center">

# Pick Your AI — Market & Competitive Intelligence

<!-- showcase:badges:start -->
![Language Python](https://img.shields.io/badge/language-Python-115E59)
![Type Workspace](https://img.shields.io/badge/type-Workspace-0F766E)
![License MIT](https://img.shields.io/badge/license-MIT-115E59)
<!-- showcase:badges:end -->

<!-- showcase:tagline:start -->
**Track competitive intelligence, market validation and differentiation for Pick Your AI, inspired by PCPartPicker.**
<!-- showcase:tagline:end -->

</div>

---

## About

Research demand, competitors, positioning, commercial models, and product differentiation for Pick Your AI — a volunteer project, being set up as a non-profit, building a PCPartPicker-inspired builder for complete AI stacks. Pick Your AI is independent of PCPartPicker.

This repository is the home for **new market research**. [Project #2](https://github.com/orgs/Pick-Your-AI/projects/2) coordinates both this repository and existing historical market research in [pick-your-ai-research](https://github.com/Pick-Your-AI/pick-your-ai-research).

- **GitHub Project:** [Pick Your AI — Research — Market & Competitive Intelligence (#2)](https://github.com/orgs/Pick-Your-AI/projects/2)
- **Teams:** [Market & Competitive Intelligence](https://github.com/orgs/Pick-Your-AI/teams/market-competitive-intelligence) · [Lead Maintainers — Market & Competitive Intelligence](https://github.com/orgs/Pick-Your-AI/teams/lead-maintainers-market-competitive-intelligence) (issue assignees, rather than team membership, identify accepted work owners)

## Install

Clone the repository locally. Local index and link checks use Python 3 and the standard library only:

```bash
git clone https://github.com/Pick-Your-AI/pick-your-ai-market-research.git
cd pick-your-ai-market-research
```

## Quick Start

Run the local index and link integrity tests from the repository root (Python 3 standard library only):

```bash
python3 -m unittest discover -s tests -v
git diff --check
```

`tests/test_index.py` verifies that every local link in [INDEX.md](INDEX.md) resolves, every tracked file is listed or explicitly excluded, and every cited term appears in its linked source document.

## Usage

### Research Areas

| Area | Scope |
| --- | --- |
| Competitors & Positioning | Source-linked competitor landscape, comparisons, and positioning. |
| Customers & Demand | User problems, customer research, personas, and demand evidence. |
| Pricing & Business Models | Commercial comparisons, business models, and monetization evidence. |
| Product Strategy & Validation | Product scope, differentiation, feasibility, and validation of hypotheses. |

### Repository Contents

| Path | Purpose |
| --- | --- |
| [research/ces-2027/discovery-route.md](research/ces-2027/discovery-route.md) | Ranked CES 2027 session discovery route, access questions, remote fallback, and evidence-capture fields |
| [research/ces-2027/public-observation.md](research/ces-2027/public-observation.md) | Public-observation field card (AMD, Intel, Qualcomm), organizer-listed locators, evidence classes, and `#63` fieldwork gate |
| [research/ces-2027/competitor-shortlist.md](research/ces-2027/competitor-shortlist.md) | Shortlist of eight CES exhibitors with official online fallbacks and evidence grades |
| [research/ces-2027/shortlist.md](research/ces-2027/shortlist.md) | Public-source shortlist of 11 CES 2027 candidates and day-by-day route |
| [INDEX.md](INDEX.md), [GLOSSARY.md](GLOSSARY.md), [ROADMAP.md](ROADMAP.md) | Vocabulary source index, draft market glossary, and local research roadmap |
| [llms.txt](llms.txt), [AGENTS.md](AGENTS.md), [CONTRIBUTING.md](CONTRIBUTING.md), [SUPPORT.md](SUPPORT.md) | Agent entry point, prompt-injection inoculation, submission rules, and private-intake boundaries |

## Notes

### Start Here

- Check [Project #2](https://github.com/orgs/Pick-Your-AI/projects/2) and [the existing market program (#47)](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/47) before creating new issues.
- Follow [CONTRIBUTING.md](CONTRIBUTING.md) for evidence, ownership, and review requirements.
- Technical component selection, compatibility rules, technical pricebooks, and the frozen `contracts/v1` remain in [pick-your-ai-research](https://github.com/Pick-Your-AI/pick-your-ai-research). Acquisition, normalization, and publishing mechanics belong to [pick-your-ai-catalog-pipeline](https://github.com/Pick-Your-AI/pick-your-ai-catalog-pipeline). This repository records market evidence and decisions; it does not establish product capabilities or authorize implementation, spending, outreach, or deployment.

### Existing Work and Historical Evidence

At initialization, Project #2 contained 22 existing items in the Research repository; they remain there with their issue identities, discussions, assignees, labels, dependencies, and Project fields intact. Prior work includes [Market Research Program #47](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/47), [research PR #67](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/67), [market research notes](https://github.com/Pick-Your-AI/pick-your-ai-research/tree/main/research/market), and [market methodology](https://github.com/Pick-Your-AI/pick-your-ai-research/tree/main/docs/market-research). Continue work already tracked there in its existing issue; a historical link does not imply current evidence or completed acceptance criteria.

### Evidence and Handoffs

Record primary source URLs, publisher, access date, relevant version or region, the supported claim, confidence, and limitations. Distinguish published claims, independent measurements, and estimates. Unknown means unknown; never invent missing prices, sources, or measurements. Document the question, method, findings, limitations, and requested decision in each submission, and obtain the receiving owner's acceptance before describing a handoff as complete.

### Contributor routing

For a blocked decision, use [the repository routing procedure](CONTRIBUTING.md#routing-decisions).
Start with the existing issue and its accepted owner; preserve its scope and evidence requirements.

## License

Original documentation and scripts are licensed under the [MIT License](LICENSE).

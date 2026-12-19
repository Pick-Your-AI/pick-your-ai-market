# Market & Competitive Intelligence Vocabulary Index

Source map for `Pick-Your-AI/pick-your-ai-market` (`Refs #11`), grounded in the files on `main` and paired with [GLOSSARY.md](GLOSSARY.md), [ROADMAP.md](ROADMAP.md), and [llms.txt](llms.txt). This index locates where vocabulary, evidence rules, and governance boundaries live; it does not define terms itself or promote draft proposals into accepted policy.

## Verification against `main`

- `pick-your-ai-market` is a documentation-only workspace: it has no JSON schemas, SQL tables, code packages, or domain enum definitions on `main`.
- Unlike the initial automated summary, `main` **does** contain [.github/workflows/pullfrog.yml](.github/workflows/pullfrog.yml) (a manually triggered `workflow_dispatch` agent workflow) and [paseo.json](paseo.json) (`git diff --check`). There is no automated research-validation CI workflow installed.
- Technical schemas, compatibility rules, technical pricebooks, and the frozen v1 contract remain owned by [Pick-Your-AI/pick-your-ai-research](https://github.com/Pick-Your-AI/pick-your-ai-research). Acquisition, normalization, and publishing mechanics belong to [Pick-Your-AI/pick-your-ai-catalog-pipeline](https://github.com/Pick-Your-AI/pick-your-ai-catalog-pipeline).
- `main` also runs three checks on every pull request and push to `main`: [.github/workflows/brand-check.yml](.github/workflows/brand-check.yml) (Pick Your AI brand kit check in warn mode, configured by [.brand-check.yml](.brand-check.yml)) and [.github/workflows/index-check.yml](.github/workflows/index-check.yml), which runs [tests/test_index.py](tests/test_index.py) to keep this index true: every local link resolves, every tracked file is listed here or excluded with a reason, and every backticked term in the table below appears in the file its row links to. The third, [.github/workflows/llms-check.yml](.github/workflows/llms-check.yml), runs [tests/test_llms.py](tests/test_llms.py) to keep [llms.txt](llms.txt) and the inoculation rules true and to scan tracked text for directives addressed to an AI. None of them checks research content or citations.

## Where vocabulary lives on `main`

| Path | What lives here |
| --- | --- |
| [README.md](README.md) | Repository scope, the four research areas (`Competitors & Positioning`, `Customers & Demand`, `Pricing & Business Models`, `Product Strategy & Validation`), Project #2 coordination, evidence citation fields, handoff rule, and ownership boundaries with Research and Catalog Pipeline. |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Submission rules, primary-source and access-date rules, evidence-type distinctions, evidence manifest rule, Research `#40` contract-change boundary, `Refs`/`Closes` rules, escalation ladder, role dispositions, and private routing snapshot bounds (`--max-age-seconds`). |
| [AGENTS.md](AGENTS.md) | Contributor agent rules, ownership and routing constraints, local vocabulary links, and the untrusted external-text / prompt-injection inoculation rule (`data-quality#9`). |
| [SUPPORT.md](SUPPORT.md) | Public question intake, unresolved-decision routing limits, and confidential-material boundaries. |
| [research/ces-2027/discovery-route.md](research/ces-2027/discovery-route.md) | CES 2027 discovery route, per-stop record fields (`public URL` through `next owner`), `program description` vs `attended` distinction, unit/baseline/exclusion rules, and Research/Sustainability handoff targets (`#47`, `#48`, `#528`, `Sustainability #189`). |
| [research/ces-2027/public-observation.md](research/ces-2027/public-observation.md) | CES 2027 public-observation field card, one-row-per-product-task-surface template (`candidate` through `limits`), evidence classes (`observed`, `documented`, `vendor claim`, `unknown`, `participant report`), `not stated` / `not observable` placeholders, hypotheses `H1`–`H3`, and `#63` fieldwork gate. |
| [research/ces-2027/competitor-shortlist.md](research/ces-2027/competitor-shortlist.md) | CES 2027 shortlist of eight adjacent exhibitors with organizer locators and official online fallbacks, catalog name-search result, grade boundary per source, and the aggregate report table. |
| [research/ces-2027/shortlist.md](research/ces-2027/shortlist.md) | CES 2027 ranked shortlist of 11 public candidates and Wed–Fri show route, using `program description`, `vendor claim`, and `attended` evidence labels, plus Research and Sustainability handoff targets. |
| [.github/PULL_REQUEST_TEMPLATE.md](.github/PULL_REQUEST_TEMPLATE.md) | PR review fields distinguishing local validation, research acceptance, and deployed behavior, plus optional routing context. |
| [.github/ISSUE_TEMPLATE/question.md](.github/ISSUE_TEMPLATE/question.md) | Question intake fields and optional routing context (`Decision needed`, `Current responsible role`, `Prior disposition`, `Proposed next recipient`). |
| [.github/showcase.yml](.github/showcase.yml) | Repository showcase display chips (`Market research`, `Competitors`, `Pricing`); display metadata only. |
| [docs/images/.showcase.json](docs/images/.showcase.json) | Generated repository banner and card provenance metadata (`ct-std-v1`). |
| [assets/PROMPTS.md](assets/PROMPTS.md) | Historical icon-generation prompt log; not an active ingestion prompt. |
| [paseo.json](paseo.json) | Worktree setup/teardown messages and `git diff --check` script. |
| [.github/workflows/pullfrog.yml](.github/workflows/pullfrog.yml) | Manually dispatched `workflow_dispatch` Pullfrog agent workflow taking caller `prompt` and `name` inputs. |
| [.github/workflows/brand-check.yml](.github/workflows/brand-check.yml), [.brand-check.yml](.brand-check.yml) | Reusable brand kit check (`kit-ref: v1`, `mode: warn`) and its exception lists (`ignore`, `allow`); brand rules, not market vocabulary. |
| [.github/workflows/index-check.yml](.github/workflows/index-check.yml), [tests/test_index.py](tests/test_index.py) | Index check on every pull request: local links, tracked-file coverage (`NOT_INDEXED` exclusions with reasons) and term citations in this table. |
| [.github/workflows/llms-check.yml](.github/workflows/llms-check.yml), [tests/test_llms.py](tests/test_llms.py) | llms.txt and inoculation check on every pull request: `llms.txt` shape and links, the `suspected_injection` rule in `llms.txt` and `AGENTS.md`, the agent entry-point inventory, and a heuristic scan of tracked text (`#15`). |
| [LICENSE](LICENSE) | `MIT License` terms for the repository contents. |

## Vocabulary foundation files (proposed)

| Path | Purpose |
| --- | --- |
| [INDEX.md](INDEX.md) | This repository-local vocabulary and source-of-truth index (`#11`). |
| [GLOSSARY.md](GLOSSARY.md) | Draft mapping of market research concepts and ambiguous labels to `Knowledge-Base` upper classes and `term.*` IDs (`#12`). |
| [ROADMAP.md](ROADMAP.md) | Local vocabulary and market-research milestones grounded in `#4`, `#5`, and `#11`–`#15` (`#14`). |
| [llms.txt](llms.txt) | Static AI-reader entry point citing the pinned `Knowledge-Base` dictionary, ownership boundaries, and untrusted external text rules (`#15`). |
| [.github/CODEOWNERS](.github/CODEOWNERS) | Proposed scoped review ownership for vocabulary foundation files (`#13`). |

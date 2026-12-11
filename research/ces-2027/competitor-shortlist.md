# CES 2027 competitor shortlist and evidence grades

Prepared for [Market #5](https://github.com/Pick-Your-AI/pick-your-ai-market/issues/5), task 1 and the grading part of task 3. It extends the three products in the [field card](public-observation.md) to eight. Use the field card's task, stop rules, row template and evidence classes for every candidate here. **Public sources only.** No contact, booking, account, upload or private exhibitor data was used.

Organizer pages for the five new rows were checked on **2026-12-10**. The three earlier rows keep their 2026-12-08 check in the field card. An organizer listing gives a place to look. It does not show which product is on display, a demo time, or that a person with your badge can enter.

## How the eight were chosen

1. **Catalog names searched first.** The Research landscape catalog ([#48](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/48), `research/market/competitors.json`) has 40 entries. Two are classed `Direct competitor`: Flocci Ask / Stack Builder and ModelFit. On 2026-12-10, an exhibitor-name search of the CES directory found no listing for any of the 40 products, or for the company or project names the catalog gives as their operators.[1] Two searches returned only unrelated companies ("Arena" and "Vast"). A name search can miss a product shown in a partner's space. So the result is "not listed under that name", not "absent from CES".
2. **Then adjacent vendors.** Each new row is a listed exhibitor with a public product page that helps someone pair a model, a runtime and a device. Pick Your AI helps with the same choice. These rows are adjacent alternatives, not proven direct substitutes. Other AI hardware exhibitors were listed (for example Tenstorrent) but were not checked as candidates. This step is a judgement and another reviewer could pick differently.
3. **Rule for each row:** a current organizer listing, one comparison question, and an official online fallback. If part of the fallback needs an account or an application, the row says so.

## Shortlist

| # | Exhibitor and product | Why it is relevant | CES locator (organizer listing) | Official online fallback | Grade boundary for this source |
|---|---|---|---|---|---|
| 1 | AMD: Ryzen AI Software | Can a reader trace a model choice to a supported execution provider and machine? | In the [field card](public-observation.md), checked 2026-12-08. | In the field card. | In the field card. |
| 2 | Intel: OpenVINO | Can a reader tell a converted model from one measured on the selected device? | In the field card, checked 2026-12-08. | In the field card. | In the field card. |
| 3 | Qualcomm: AI Hub | Can a reader tell whether "optimized" means measured on the target device? | In the field card, checked 2026-12-08. | In the field card. | In the field card. |
| 4 | Microsoft: Foundry Local | It has a curated model catalog. Microsoft says it selects the execution provider and "the best-performing variant" for the device. So it makes a stack choice for the user. | Wynn Encore Hospitality Suites, 6 listings.[2] | Microsoft Learn: *What is Foundry Local?*, checked 2026-12-10.[7] | The listed features are `documented`. "Best-performing" for a given device is a `vendor claim` until a reviewer sees which variant ran and a measurement. |
| 5 | NVIDIA: TensorRT-LLM | Its support matrix lists supported models and supported GPU architectures. A builder can check both lists before choosing a GPU. | Fontainebleau meeting rooms, 17 listings (for example Capri 10 and Capri 11). One sponsored session, *Physical AI From Concept to Production*.[3] | TensorRT-LLM support matrix, checked 2026-12-10.[8] | The model list and the GPU list are separate. Each one is `documented`. A specific model × GPU pair is not documented by this page: grade it `unknown` unless another source shows it. The page says the team does not develop or test on unlisted GPU architectures. Record "not tested by vendor", not "does not work". |
| 6 | Arm: Kleidi | Arm says Kleidi speeds up models in common frameworks (PyTorch, ExecuTorch, llama.cpp) on Arm CPUs. A builder must decide if that changes the device choice. | Venetian Level 3, Lido 3102 and Lido 3103.[4] | Arm Kleidi overview page, checked 2026-12-10.[9] | The speed-up figures on the page ("up to" 18 times, an "estimated" 12 times) are `vendor claim`s. Each one needs its baseline, model and device before a comparison. |
| 7 | MediaTek: NeuroPilot | Tools and an NPU simulator for on-device AI on MediaTek chips. MediaTek says the simulator helps estimate performance in early-stage AI development. | LVCC Central Hall, booth 23017.[5] | NeuroPilot portal, checked 2026-12-10.[10] | The portal links public "Platforms" and "AI Simulator" pages. Grade from those pages. The SDK and platform documents need an access application: mark only rows that need those documents `not observable`, with that reason. Do not apply for access for this protocol. |
| 8 | Liquid AI: Liquid Foundation Models library | It publishes open-weight models with guidance on format and runtime for phones, laptops and other devices. It starts the same choice from the model side. | Wynn Encore Hospitality Suites, 2 listings.[6] | Liquid AI model library documentation, checked 2026-12-10.[11] | The page says a downloadable format does not establish every runtime's support for it. Grade a model × runtime pair `documented` only when the model page names that runtime. |

**Not a ranking.** Row order is the order of work. It does not say which product is a bigger competitor or a better product. No product is confirmed as shown at CES. If a booth has no relevant demo, use the fallback. Grade from the fallback, so the result can be `documented` or `vendor claim`, never `observed`.

## Evidence grades

Use the classes in the [field card](public-observation.md) without change: `observed`, `documented`, `vendor claim`, `unknown`, and `participant report` only for #63-approved research. This file adds no class. The notes below show how to apply the classes to these eight sources.

- `observed` needs a named action and its result that the reviewer saw. A slide, a video or a statement from staff is not `observed`. If the version is not given, write `not stated`, as the field card says.
- `documented` needs a public vendor document that describes the capability. Record the access date, because most of these pages have no version. A page that only says a format exists or a model is "optimized" does not document that a pair works.
- `vendor claim`: keep "up to", "estimated" and any missing baseline word for word. Several sources that repeat a claim do not make it `documented`.
- `not observable` is the field card's placeholder for a surface the reviewer could not reach (private room, account needed, application needed, no demo). Give the reason. A row marked `not observable` gets no evidence class.

A second reviewer must be able to reach the same grade from the locator alone.

Do not photograph or film an exhibitor's product without that exhibitor's permission. The source for this rule covers only the Cosmopolitan hospitality suites: the CES 2027 guide for those suites allows cameras, but forbids pictures or video of an exhibitor's product without that exhibitor's permission, and lets exhibitors report it to security [12]. No 2027 rule for the show floor or other venues was found. Apply the same rule there as a safe default, not as a CES rule. A photo is not needed for any grade, and the [field card](public-observation.md) already keeps photos out of Git.

## Aggregate report format

Make one table for the whole CES trip. Count rows from the field card template (`candidate | task | surface/version | date | exact action | outcome | evidence class | public locator | limits`). Count by candidate and task. Do not report people.

| Candidate | Task | Rows attempted | observed | documented | vendor claim | unknown | not observable (reasons) |
|---|---|---|---|---|---|---|---|
| [name] | [task] | [n] | [n] | [n] | [n] | [n] | [n] ([reasons]) |
| **Total** | | [n] | [n] | [n] | [n] | [n] | [n] |

The last five columns are exclusive. They add up to "Rows attempted". `participant report` rows are not in this table. Report them only through [Research #63](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/63), after #63 accepts the method.

Under the table, write in plain sentences:

- which surfaces were not available, and why;
- any locator that changed from this sheet;
- which rows go to [#49](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/49) (capabilities) and which go to [#52](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/52) (hypotheses).

Eight demos chosen by vendors are not a sample of the market. Do not report shares, prevalence, demand or willingness to pay.

## Limits

- Organizer data can change before 2027-01-06. Recheck every locator on the day before you use it.
- The catalog was searched by exhibitor name only. Keyword and partner-booth searches were not done.
- The product in each row is an inference from public vendor pages. No source checked here links that product to a CES booth.
- The fallback pages have no version. Record the access date with each row. These pages can change without notice.
- The Microsoft Learn page says it was written with AI assistance. Treat it as Microsoft's own documentation, with the same limits as other vendor pages.
- The AMD, Intel and Qualcomm locators were not rechecked for this file.

## Sources

[1] CES 2027 exhibitor directory, exhibitor-name search, https://exhibitors.ces.tech/8_0/index.cfm, searched 2026-12-10. The searches covered each product name in the 40 entries, and each company or project operator name where the catalog gives one (people's names were not searched), in `research/market/competitors.json` at Research `main` on that day. Tenstorrent returned a listing in the same runs, which shows the search worked.

[2] Microsoft, https://exhibitors.ces.tech/8_0/exhibitor/exhibitor-details.cfm?exhid=00130000008Rq2VAAS, checked 2026-12-10.

[3] NVIDIA Corporation, https://exhibitors.ces.tech/8_0/exhibitor/exhibitor-details.cfm?exhid=00130000008RqIoAAK, checked 2026-12-10.

[4] Arm Ltd, https://exhibitors.ces.tech/8_0/exhibitor/exhibitor-details.cfm?exhid=00130000008RrnkAAC, checked 2026-12-10.

[5] MediaTek, https://exhibitors.ces.tech/8_0/exhibitor/exhibitor-details.cfm?exhid=0013000001KaMQIAA3, checked 2026-12-10.

[6] Liquid AI, https://exhibitors.ces.tech/8_0/exhibitor/exhibitor-details.cfm?exhid=001Pp00002MF1B2IAL, checked 2026-12-10.

[7] https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local, checked 2026-12-10.

[8] https://nvidia.github.io/TensorRT-LLM/reference/support-matrix.html, checked 2026-12-10.

[9] https://www.arm.com/markets/artificial-intelligence/software/kleidi, checked 2026-12-10.

[10] https://neuropilot.mediatek.com/, checked 2026-12-10.

[11] https://docs.liquid.ai/lfm/models/complete-library, checked 2026-12-10.

[12] CES 2027 Exhibitor Guide: Cosmopolitan Hospitality Suites, "Photography/Video Regulations", https://www.ces.tech/media/utpitnum/ces-2027-cosmo-hospitality-suite-exhibitor-guide-final.pdf, checked 2026-12-11. This is the suite guide; a 2027 rule for the main show floor was not found.

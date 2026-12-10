# CES 2027 competitor shortlist and evidence grades

Prepared for [Market #5](https://github.com/Pick-Your-AI/pick-your-ai-market/issues/5), task 1 and the grading part of task 3. It extends the three products in the [field card](public-observation.md) to eight. Use the field card's task, stop rules and row template for every candidate here. **Public sources only.** No contact, booking, account, upload or private exhibitor data was used.

Organizer pages for the five new rows were checked on **2026-12-10**. The three earlier rows keep their 2026-12-08 check in the field card. A listing is a location lead. It does not show which product is on display, a demo time, or that a person with your badge can enter.

## How the eight were chosen

1. **Direct competitors first.** The Research landscape catalog ([#48](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/48)) names the nearest substitutes. On 2026-12-10, an exhibitor-name search of the CES directory returned no result for Hugging Face, Ollama, OpenRouter, Runpod, Artificial Analysis, Vast.ai, LM Studio, Unsloth, Dify, n8n or LangChain.[1] A name search can miss a product shown inside a partner's space, so this is "not listed under that name", not "absent from CES".
2. **Then adjacent vendors.** Each remaining row is a listed exhibitor with a public product surface that helps someone pair a model, a runtime and a device. That is the same choice Pick Your AI helps with. These are adjacent alternatives, not proven direct substitutes.
3. **Rule for each row:** a current organizer listing, one comparison question, and an official online fallback that a reviewer can read without an account.

## Shortlist

| # | Exhibitor and product | Why it is relevant | CES locator (organizer listing) | Official online fallback, checked 2026-12-10 | Grade boundary for this source |
|---|---|---|---|---|---|
| 1 | AMD: Ryzen AI Software | See the [field card](public-observation.md). | See the field card (checked 2026-12-08). | See the field card. | See the field card. |
| 2 | Intel: OpenVINO | See the field card. | See the field card (checked 2026-12-08). | See the field card. | See the field card. |
| 3 | Qualcomm: AI Hub | See the field card. | See the field card (checked 2026-12-08). | See the field card. | See the field card. |
| 4 | Microsoft: Foundry Local | It ships a curated model catalog and says it picks the execution provider and "the best-performing variant" for the device. That is a stack choice made for the user. | Wynn Encore Hospitality Suites, 6 listings.[2] | Microsoft Learn: *What is Foundry Local?*[7] | The listed features are `documented`. "Best-performing" for a given device is a `vendor claim` until a reviewer sees the variant and a measurement. |
| 5 | NVIDIA: TensorRT-LLM | Its support matrix pairs model architectures with GPU architectures. Readers use it to rule a pairing in or out. | Fontainebleau meeting rooms, 17 listings (for example Capri 10 and Capri 11). One sponsored session, *Physical AI From Concept to Production*.[3] | TensorRT-LLM support matrix.[8] | A listed pairing is `documented`. The page says unlisted GPU architectures are not developed or tested by the team and get community support only. Record "not tested by vendor", not "does not work". |
| 6 | Arm: Kleidi | Arm says Kleidi speeds up models inside common frameworks (PyTorch, ExecuTorch, llama.cpp) on Arm CPUs. A builder must decide if that changes a device choice. | Venetian Level 3, Lido 3102 and Lido 3103.[4] | Arm Kleidi overview page.[9] | Speed-up figures on the page ("up to" 18 times, an "estimated" 12 times) are `vendor claim`s. Each needs its baseline, model and device before it can be compared. |
| 7 | MediaTek: NeuroPilot | Toolkit and NPU simulator for on-device AI on MediaTek chips. It helps estimate performance before hardware is chosen. | LVCC Central Hall, booth 23017.[5] | NeuroPilot portal.[10] | The portal is public, but the SDK and platform documents need an access application. Without approved access, mark capability rows `not observable` with that reason. Do not apply for access for this protocol. |
| 8 | Liquid AI: Liquid Foundation Models library | It publishes small open-weight models with per-format and per-runtime guidance for phones, laptops and other devices. That is a model-first route to the same choice. | Wynn Encore Hospitality Suites, 2 listings.[6] | Liquid AI model library documentation.[11] | Its own page says a downloadable format does not establish every runtime's support for it. Grade a model × runtime pair `documented` only when the model page names that runtime. |

**Not a ranking.** Row order is the order of work, not a judgement of threat or quality. Products are not confirmed as shown at CES. If a booth has no relevant demo, use the fallback and label the row `program description` or `documented`, not `observed`.

## Evidence grades

Use the four classes from the field card. Do not add new classes in field notes.

| Grade | Use it when | Do not use it when |
|---|---|---|
| `observed` | The reviewer saw a named action and its result, on a named device and version, at the booth or in a public demo. | The result was on a slide, in a video, or told by staff. |
| `documented` | A public, dated vendor document states the capability or pairing. | The document only says a format exists or a model is "optimized". |
| `vendor claim` | The vendor asserts it (stage, slide, page, staff) without a run or document that shows it. Keep "up to", "estimated" and missing baselines word for word. | Never upgrade a vendor claim because several sources repeat it. |
| `unknown` | Evidence is missing or conflicts. | — |

Two extra labels describe access, not capability: `not observable` (with the reason: private room, account needed, application needed, no demo) and `participant report` (only after [Research #63](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/63) accepts the method). A second reviewer must be able to reach the same grade from the locator alone.

## Aggregate report format

Report one table per CES visit. Count rows from the field card template (`candidate | task | surface/version | date | exact action | outcome | evidence class | public locator | limits`). Do not report people.

| Candidate | Rows attempted | observed | documented | vendor claim | unknown | not observable (reason) |
|---|---|---|---|---|---|---|
| [name] | [n] | [n] | [n] | [n] | [n] | [n] ([reasons]) |
| **Total** | [n] | [n] | [n] | [n] | [n] | [n] |

Under the table, list in plain sentences: which surfaces were unavailable and why; any change to a locator against this sheet; and which rows go to [#49](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/49) (capabilities) or [#52](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/52) (hypotheses). Eight vendor-chosen demos are not a sample of the market. Do not report shares, prevalence, demand or willingness to pay.

## Limits

- Organizer data can change before 2027-01-06. Recheck every locator on the day before use.
- Direct competitors were searched by exhibitor name only. Keyword and partner-booth searches were not done.
- The product named in each row is an inference from public vendor pages. No source checked here links that product to a CES booth.
- Fallback pages are unversioned web pages. Record the access date with each row. The TensorRT-LLM and Liquid AI pages may change without notice.
- AMD, Intel and Qualcomm locators were not rechecked for this file.

## Sources

[1] CES 2027 exhibitor directory, exhibitor-name search, https://exhibitors.ces.tech/8_0/index.cfm, searched 2026-12-10. Tenstorrent returned a listing in the same run as a positive control.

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

# CES field card: observe a product, not a person

Prepared for [Market #5](https://github.com/Pick-Your-AI/pick-your-ai-market/issues/5). **Public-observation protocol only.** No interviews, recruitment, recordings or results. Scope: what a public product surface actually exposes when someone must choose a model, runtime and device. A stage pitch is not proof that its audience needs this builder.

## Three adjacent alternatives worth checking

Organizer and vendor pages checked 2026-12-05. The companies are listed exhibitors, not necessarily presenters of these products. No booth number was established from the three profiles. Use the linked public documentation if a demo is absent, private, or inaccessible. Do not open an account, upload a model, or run a paid job for this protocol.

| Listed exhibitor | Candidate and comparison task | Online fallback and boundary |
|---|---|---|
| AMD [9] | Ryzen AI Software: can a reader trace a model choice to a supported execution provider and machine configuration? | AMD’s Ryzen AI Software 1.9.0 release and pinned inference examples.[12] A configuration table is documentation, not a run. |
| Intel [10] | OpenVINO: can a reader distinguish a converted model from one benchmarked on the selected device? | OpenVINO 2026.5.0 release notes.[13] A model-hub link is not evidence that a specific pairing works. |
| Qualcomm [11] | AI Hub: can a reader take a named model, identify a target device and tell whether “optimized” means measured there? | AI Hub lists Qwen3-4B; the matching publisher card is pinned for replay.[14] A card label is a vendor claim, not an independent benchmark. |

## Repeat the same public task

1. Declare the question first: “Can I explain why I would try this model on this device?” Choose one named model and one target. Record version if given; otherwise `not stated`.
2. Follow the public demo or documentation from selection to result. Look for a runtime/version, supported device, measured or estimated quantity, and exclusions. If shown only a recording or slide, record that fact. Do not infer a live run.
3. Try to answer “what changes if the device changes?” and “what does the quoted unit exclude?” Record the step that supplies the answer, contradicts it, or leaves it unknown. A missing price is not free.
4. Stop if the source needs personal data, a private invitation, or an upload. Note `not observable` with the reason. A gap in this route is not proof the feature is absent.

**One row per product × task × surface**, not per person. Template: `candidate | task | surface/version | date | exact action | outcome | evidence class | public locator | limits`. Classes: `observed` = reviewer saw a named action and result; `documented` = a public manual describes it; `vendor claim` = assertion without that artifact; `unknown` = insufficient evidence. Reserve `participant report` for #63-approved research. Do not write names, quotes, photos, recordings or badge data. Never copy a non-public slide deck to Git.

**Calibration example (not field data):** a manual lists a device; a booth slide says “works on all devices”; neither provides a run. Record one documented pairing and one vendor claim. Leave the changed-device outcome unknown. Do not report two successful runs. A second reviewer should be able to recover the same grade from the locator.

## Questions to take to Research, not to attendees

| Hypothesis, not a finding | Neutral prompt for a future authorized session | What would weaken it? |
|---|---|---|
| H1: people combine several sources to rule out a stack. | Recent decision: “What did you look at or use?” Use Part B4; accept a single source or no decision. | One source or no search repeatedly suffices. |
| H2: missing compatibility conditions cause rework. | Parts B6–8: “What information were you missing, if anything?” Ask what happened afterwards without suggesting a failure. | No missing information, or missing details did not change the outcome. |
| H3: present costs are hard to compare. | Part C2, before showing a prototype: “What does that cost today, in money or time? Who pays for it?” Only then, if authorized, show a neutral case and ask what is clear or missing. | A known total already supports the decision, or no spend applies. |

Use the [existing guide](https://github.com/Pick-Your-AI/pick-your-ai-research/blob/01608126652bd67bafd61763039a2e2d9ffaf8e1/research/market/customers.md) and [fieldwork gate](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/63). Before any contact, #63 must accept the recruitment channel, consent text, access owner, storage location, retention/deletion rule and aggregate-release controls. If any is unset, stop at public observation. No price prompt, sign-up sheet, or new approval path is proposed.

**Handoff:** send competitors' documented/observed capabilities to [#49](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/49), hypotheses to [#52](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/52), and participant-method decisions to #63. Report counts by task and evidence class, with the number attempted, unavailable surfaces and reasons. A vendor-selected show demo and a convenience sample cannot establish prevalence, demand or willingness to pay.

## Sources

[9] https://exhibitors.ces.tech/8_0/exhibitor/exhibitor-details.cfm?exhid=0013000001KaM7tAAF
[10] https://exhibitors.ces.tech/8_0/exhibitor/exhibitor-details.cfm?exhid=0013000001LXENOAA5
[11] https://exhibitors.ces.tech/8_0/exhibitor/exhibitor-details.cfm?exhid=00130000008Rq1wAAC
[12] [AMD Ryzen AI 1.9.0 release](https://github.com/amd/RyzenAI-SW/releases/tag/v1.9.0) · [Ryzen AI inference guide at the release commit](https://github.com/amd/RyzenAI-SW/blob/09a18d01bd14ea95bd66a4647590436f9c1ae8c3/LLM-examples/oga_api/README.md)
[13] https://github.com/openvinotoolkit/openvino/releases/tag/2026.5.0
[14] [Qualcomm AI Hub: Qwen3-4B](https://aihub.qualcomm.com/models/qwen3_4b) · [publisher card at the checked revision](https://huggingface.co/qualcomm/Qwen3-4B/blob/f7651d8e1ba64c36581aa8c343039619f250dd9a/README.md)

# CES field card: observe a product, not a person

Prepared for [Market #5](https://github.com/Pick-Your-AI/pick-your-ai-market/issues/5). **Public-observation protocol only.** No interviews, recruitment, recordings or results. Scope: what a public product surface actually exposes when someone must choose a model, runtime and device. A stage pitch is not proof that its audience needs this builder.

## Three adjacent alternatives worth checking

Organizer and vendor pages first checked 2026-12-05; the location/access addendum below was checked 2026-12-08. The companies are listed exhibitors, not necessarily presenters of these products. Use the linked public documentation if a demo is absent, private, or inaccessible. Do not open an account, upload a model, or run a paid job for this protocol.

| Listed exhibitor | Candidate and comparison task | Online fallback and boundary |
|---|---|---|
| AMD [9] | Ryzen AI Software: can a reader trace a model choice to a supported execution provider and machine configuration? | AMD’s Ryzen AI Software 1.9.0 release and pinned inference examples.[12] A configuration table is documentation, not a run. |
| Intel [10] | OpenVINO: can a reader distinguish a converted model from one benchmarked on the selected device? | OpenVINO 2026.5.0 release notes.[13] A model-hub link is not evidence that a specific pairing works. |
| Qualcomm [11] | AI Hub: can a reader take a named model, identify a target device and tell whether “optimized” means measured there? | AI Hub lists Qwen3-4B; the matching publisher card is pinned for replay.[14] A card label is a vendor claim, not an independent benchmark. |

### Organizer-listed locations and access limits

The official exhibitor PDF is headed **CES 2027, Exhibitor Listing as of 12/8/26**.[15] These are location leads, not confirmed product demos or appointments. Page numbers count the first PDF page as page 1.

| Exhibitor | Listed locator, checked 2026-12-08 | Planning boundary |
|---|---|---|
| AMD | **CP719**; also Venetian Palazzo Hospitality Suites, including numbered listings 2, 3 and 4 (PDF p. 3).[15] | The campus map places CP100–CP999 in LVCC Central Plaza.[18] Neither the listing nor map identifies a Ryzen AI Software demo or grants suite access. |
| Intel | **Delfino** and rooms in the Lando, Marcello and Zeno groups, including **Lando 4201A** and **Zeno 4704** (PDF p. 55; full room list there).[15] | These room groups are on Venetian Level 4 in the campus map.[16] They are separate locators from the LVCC Intel panel in the [discovery route](discovery-route.md); OpenVINO demo content and walk-in access remain unverified. |
| Qualcomm | **4901**, **Chambertin 1**, **Chambertin 2**, and multiple Wynn Encore Hospitality Suites listings (PDF p. 89).[15] | No checked source establishes which location, if any, will expose AI Hub or a public model/device comparison. Keep the online fallback available. |

CES 2027 is January 6–9 in Las Vegas.[9–11] The organizer limits attendance to approved industry registrants aged 18 or older; it is not open to the general public.[17] Here, **public observation** means an openly presented product surface that the observer is authorized to access, not unrestricted entry. A public directory entry does not establish badge entitlement, suite invitation, a demonstration time, or permission to record people. Recheck the current directory/maps and access conditions before using a locator; if access is private or unconfirmed, use the documentation fallback. The #63 participant-work gate below is unchanged.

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

[15] [CES official exhibitor listing](https://exhibitors.ces.tech/8_0/exhibitor/exhibitor-list.cfm?export=pdf), header dated 2026-12-08; 138-page export checked that day. [AMD p. 3](https://exhibitors.ces.tech/8_0/exhibitor/exhibitor-list.cfm?export=pdf#page=3), [Intel p. 55](https://exhibitors.ces.tech/8_0/exhibitor/exhibitor-list.cfm?export=pdf#page=55), [Qualcomm p. 89](https://exhibitors.ces.tech/8_0/exhibitor/exhibitor-list.cfm?export=pdf#page=89). The export can change; these page references describe the checked edition.

[16] [CES Venetian campus map](https://www.ces.tech/media/nc4b3iqn/venetian-map-ces2027.pdf), map dated 2026-09-29, checked 2026-12-08; locations subject to change.

[17] [CES registration information: Who Can Attend](https://www.ces.tech/attendee-guides/registration-information/), checked 2026-12-08.

[18] [CES LVCC campus map](https://www.ces.tech/media/1kqatmqa/lvcc-map-ces-2027.pdf), map dated 2026-09-29, checked 2026-12-08; locations subject to change. Use the [current official floorplan entry point](https://exhibitors.ces.tech/8_0/floorplan/index.cfm) for a later recheck.

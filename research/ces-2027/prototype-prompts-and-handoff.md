# CES 2027: parallel tasks, prototype feedback prompts and proposed handoff

Prepared for [Market #5](https://github.com/Pick-Your-AI/pick-your-ai-market-research/issues/5). This file adds the two parts of the #5 deliverable that were still missing: the **prototype feedback prompts** and one **proposed evidence handoff** for the existing Research issues. It also lays out the **parallel tasks** from task 2 side by side. It reuses the [field card](public-observation.md) and the [competitor shortlist](competitor-shortlist.md) without changing their task, row template or evidence classes.

**Public material only.** No new source was fetched for this file. Every fact here comes from the two merged files above. It names no person, holds no contact details, and uses no private exhibitor data, meeting notes or private repository content. Nothing here authorizes contact, recruitment, recording, a sign-up sheet, a price question or spending.

## Where each #5 criterion is met

| #5 acceptance criterion | Where it is met on `main` after this change | What is still open |
|---|---|---|
| 1. Shortlist up to eight competitors with relevance, booth or session, source date and an official online fallback. | [Shortlist](competitor-shortlist.md#shortlist) (eight rows) and the [field card's three rows and locators](public-observation.md#three-adjacent-alternatives-worth-checking). | Recheck every locator before use (organizer data can change before 2027-01-06). |
| 2. Prepare parallel tasks for observing demos and contextual questions on a recent real stack choice, existing tools, compatibility checks and cost uncertainty. | [The four-step public task](public-observation.md#repeat-the-same-public-task) and [Parallel tasks](#parallel-tasks) below. | Track B runs only after Research #63 accepts the method. |
| 3. Evidence grades and an aggregate format that separate observed behavior, vendor claims, documented capabilities and interview findings; up to three hypotheses mapped to neutral prompts; limits of a trade-show sample. | [Evidence grades](competitor-shortlist.md#evidence-grades), [Aggregate report format](competitor-shortlist.md#aggregate-report-format), hypotheses `H1`–`H3` in the [field card](public-observation.md#questions-to-take-to-research-not-to-attendees), and [Limits of a trade-show sample](#limits-of-a-trade-show-sample) below. | None for preparation. |
| 4. Route recruitment channel, consent, data access, storage and deletion to #63 before contact; complete public-observation preparation independently. | [The #63 gate](#the-63-gate-for-any-participant-work) and [Proposed evidence handoff](#proposed-evidence-handoff) below. | Acceptance by the receiving Research workstreams. This file proposes the handoff; it does not record acceptance. |

## Parallel tasks

Two tracks run on the same four themes from #5. **Track A** is public observation of a product surface. It can be prepared and run now, under the field card's stop rules. **Track B** is a contextual question to a person about their own recent choice. It is written down here so the two tracks line up, but it is **not run** until [Research #63](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/63) accepts the method.

| #5 theme | Track A: what to look for on a public demo or its fallback | Track B: contextual question (only after #63 accepts) | Hypothesis |
|---|---|---|---|
| Recent real stack choice | Can the surface take one named model and one target device from selection to a result? Record the runtime, version and device, or `not stated`. | The field card's Part B4 prompt: "What did you look at or use?" about one recent decision. Accept "no decision". | `H1` |
| Existing tools | Which other tools, model hubs or documents does the surface send the reader to before a choice can be made? Count the hops. | Part B4, same answer. Ask which sources they used, in their order, without naming any product. | `H1` |
| Compatibility checks | Answer "what changes if the device changes?" from the surface alone. Record the step that answers it, contradicts it or leaves it `unknown`. | Parts B6–8: "What information were you missing, if anything?" Then what happened afterwards, without suggesting a failure. | `H2` |
| Cost uncertainty | Answer "what does the quoted unit exclude?" Keep "up to", "estimated" and any missing baseline word for word. A missing price is not free. | Part C2, before any prototype: "What does that cost today, in money or time? Who pays for it?" | `H3` |

Track A writes one row per product × task × surface, using the field card's row template and evidence classes. Track B answers are `participant report` rows and never go into the Track A table.

Part numbers refer to the [pinned Research customer guide](https://github.com/Pick-Your-AI/pick-your-ai-research/blob/01608126652bd67bafd61763039a2e2d9ffaf8e1/research/market/customers.md), exactly as the field card cites it. This file does not change that guide or add prompts to it.

### Run our own prototype through Track A

Run the current public Pick Your AI build through the same four-step task as the eight shortlisted products, before CES and without any participant. Record its commit or version in the `surface/version` column. Grade it with the same classes: a reviewer's own run of our build is `observed` for that build only. This gives Track A a like-for-like row for our product. It says nothing about whether anyone else needs it.

## Prototype feedback prompts

**Status: proposed, not approved for use.** These prompts are for a future session only after #63 accepts the recruitment channel, consent text, access owner, storage location, retention and deletion rule, and aggregate-release controls. Until then, the only use of a prototype is the reviewer's own Track A run above.

Ask them in this order, and only after the person has answered the Track B question for their own recent choice, so the prototype does not shape that answer. Use the person's own task, not one we supply. If they have no recent task, stop.

| Prompt | What it tests | Hypothesis | What would weaken it |
|---|---|---|---|
| P1: "Using this page, what would you choose for the task you just described? Talk me through it." | Whether the page supports a choice at all. | `H1` | They choose without using the page, or name a single outside source that settles it. |
| P2: "Is there anything here you would check somewhere else before trusting it? Where?" | Whether the page removes or adds outside sources. | `H1` | They would check nothing else, or check the same sources as before. |
| P3: "If the device in your task changed, what on this page would tell you what changes?" | Whether compatibility conditions are visible. | `H2` | They find the answer as easily elsewhere, or it does not matter to their task. |
| P4: "Which number here would you use to compare options? What do you think it includes, and what does it leave out?" | Whether cost units and exclusions are readable. | `H3` | They already know their total, or no spend applies. |
| P5: "What, if anything, is missing that you would need before deciding?" | Open gaps the prompts above did not cover. | none | "Nothing" is a valid answer. Record it. |

Rules for the session:

- Never ask whether they would use, buy, recommend or pay for Pick Your AI, and never ask them to rate it. A show-floor answer to those questions is not evidence of demand or willingness to pay.
- Do not explain or defend the page while they answer. If they ask what something means, note that they asked, then answer.
- Record what they did and the gaps they named, in aggregate. Write no names, quotes, photos, recordings or badge data unless the consent text that #63 accepted allows it.
- Stop if the person offers personal, health or employer-confidential details. Do not write them down.

## The #63 gate for any participant work

Before any contact for Track B or the prototype prompts, #63 must accept each item below. If any item is unset, stop at Track A.

| Item #63 must accept | Proposed default for #63 to accept or change |
|---|---|
| Recruitment channel | None proposed. No sign-up sheet, cold approach or booth recruitment is part of this plan. |
| Consent text | Written consent accepted by #63, shown before the first question. |
| Data access owner | A named Research owner chosen by #63, not by this repository. |
| Storage location | A private location chosen by #63. Never this public repository. |
| Retention and deletion | A deletion date set by #63, and deletion on request. |
| Aggregate-release controls | Only counts by prompt and theme leave the private store. No row that could identify a person is published. |

## Proposed evidence handoff

Each line below is a proposal. It becomes a handoff only when the receiving workstream accepts it in its own issue. This file records no acceptance, and no comment has been posted to those issues.

| Send to | What is sent | Format | Decision requested |
|---|---|---|---|
| [Research #49](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/49) (competitive feature matrix) | Track A rows graded `observed` or `documented`, per candidate and task, with locator and access date. `vendor claim` rows go separately, labeled as claims. | The [aggregate report table](competitor-shortlist.md#aggregate-report-format), plus the row-level table it counts. | Accept the rows as inputs to the matrix, or say which grade or field is missing. |
| [Research #52](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/52) (customer research and personas) | `H1`–`H3`, the Track B mapping above, prompts P1–P5, and what Track A showed for each hypothesis. | This file and the field card, by link. | Accept, change or drop each hypothesis and prompt. |
| [Research #63](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/63) (fieldwork and demand) | Every item in the #63 gate table above. | This file, by link. | Accept or reject participant work for CES 2027. Without acceptance, only Track A runs. |

The [discovery route](discovery-route.md) for #4 also routes feature evidence to [Research #48](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/48). This file follows the field card and sends competitor capabilities to #49. The #49 and #48 owners can decide whether one should receive both.

A maintainer can post this text on each receiving issue once the work is reviewed:

> Proposed handoff from Market #5 (CES 2027 customer discovery). The prepared instrument, evidence grades, hypotheses H1–H3, parallel tasks and draft prototype prompts are in `research/ces-2027/` in pick-your-ai-market-research. Participant work stays gated on Research #63. Please accept, change or decline the part that belongs to this issue.

## Limits of a trade-show sample

- The demos are chosen by vendors. Eight of them are not a sample of the market.
- Anyone met at CES is an approved industry registrant aged 18 or older, which is not the general public, and is self-selected by walking up to a booth.
- A show demo can be a recording, a slide or a staff walkthrough. None of these is `observed` unless the reviewer saw a named action and its result.
- Counts from Track A and Track B cannot establish prevalence, demand or willingness to pay. Report them as counts, with the number attempted and the surfaces that were unavailable, and why.
- A finding that a surface lacks something is a gap in this route, not proof that the feature does not exist.

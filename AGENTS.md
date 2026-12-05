# Market research contributor instructions

Read README.md, CONTRIBUTING.md and the issue's live instructions before preparing work.

- New market research belongs here. Existing Research issues, evidence and decision records stay in place unless a separate migration is explicitly authorized.
- Search both repositories and Project #2 before creating issues, PRs or reports. Record prior work and avoid duplicate backlogs.
- Preserve live assignees, labels, statuses, priorities, workstream fields and dependencies. Team membership is not accepted issue ownership.
- Record primary sources, access dates, claim scope, conditions, confidence and limitations. Do not invent findings, prices or measurements.
- Keep technical component decisions, compatibility, pricebooks and frozen v1 contracts with their Research owners. Use the existing handoff process rather than creating a competing schema.
- Do not commit credentials, personal/customer content, raw datasets, model weights or large evidence downloads.
- Run the checks described in CONTRIBUTING.md. State what remains unverified; do not claim CI, deployment, automatic refresh or research acceptance from this initial repository setup.

## Decisions and escalation

For unresolved decisions, follow [CONTRIBUTING.md#routing-decisions](CONTRIBUTING.md#routing-decisions)
and the [canonical escalation guide](https://github.com/Pick-Your-AI/.github/blob/main/docs/governance/ESCALATION.md).
Refresh private routing evidence before choosing a recipient. Report unresolved
roles and failed or stale lookups explicitly; do not infer accepted ownership from
membership or access. Preserve the existing assignee, local gates and private-reporting
boundaries. Central links depend on the governance change merging; no automatic
routing, permission change or recurring job is enabled by these instructions.

## Automated review

Pullfrog reviews every pull request and every new issue in this repo, running
`deepseek-v4.1-flash-fast` through the Coral Bricks gateway. Two workflows:
`.github/workflows/pullfrog-review.yml` for pull requests and
`.github/workflows/pullfrog-issue-review.yml` for issues. Both post as `pullfrog[bot]`.

**Both reviewers are advisory.** Neither is a required check and neither blocks a merge.
Their threads still get resolved, but nobody waits on them and nobody has to act on a
finding.

Add the `no-review` label to a pull request or an issue to skip it. Pullfrog reviews a
pull request once, when it opens or becomes ready for review, so pushing a fix does not
trigger another round.

### Handling review feedback

1. Poll the pull request for new reviewer comments.
2. For each finding, decide whether it is real and in scope. Fix it if so. If it is not,
   say why in a reply (wrong, out of scope, or already handled) and move on.
3. Commit the fix and push.
4. Reply on the thread naming what changed (for example `fixed in <sha>`), or give the
   reason you are declining, then resolve the thread either way.

On issues, Pullfrog posts at most one comment, and only when something would change what
a maintainer does next. Most issues get no comment at all. It never labels, closes or
edits an issue, so there is nothing to resolve there.

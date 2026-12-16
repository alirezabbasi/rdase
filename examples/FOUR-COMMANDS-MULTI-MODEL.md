# Four commands, many models

RDASE keeps the instructions for moving a product forward constant, even when the execution model changes. The repository carries the accepted baseline, active work package, decisions, findings, and verification evidence across sessions. A model can be replaced without resetting the project or lowering the bar.

![PLAN leads to EXECUTE and independent REVIEW. REJECT loops back to EXECUTE; ACCEPT leads to PROGRESS and the next PLAN.](../assets/four-command-loop.svg)

## The four commands, verbatim

Each block is ready to copy. The lessons below explain how to route the next step; they are not instructions to append to the prompts.

```text
PLAN
Inspect the accepted repository baseline, product roadmap and task registry. Select the highest-priority deliverable product capability and prepare one coherent vertical work package with executable acceptance criteria. Persist it in the repository.
```

```text
EXECUTE
Execute the active work package end-to-end. Autonomously implement, test, diagnose and correct issues, including outstanding independent review findings. Preserve approved architecture, security and product requirements. Persist the execution report and reproducible verification evidence. Continue until ready for independent acceptance or a genuine authority blocker is identified.
```

```text
REVIEW
Independently review the pinned candidate against its approved acceptance criteria, architecture, security and product requirements. Reproduce material verification evidence. Issue ACCEPT or REJECT with consolidated actionable findings and persist the review. Do not introduce new requirements or unnecessary complexity.
```

```text
PROGRESS
Verify and record the independent acceptance. Reconcile the repository baseline, task registry and product roadmap. Identify the next highest-value deliverable product capability. Preserve unresolved authority decisions and release blockers. Do not reopen accepted decisions without material evidence.

Before selecting the next capability, compare the observed user outcome with the agreed baseline and target. Record what the evidence shows and what remains unknown. Use that comparison to decide whether to build, improve, or measure next.
```

## What a model handoff looks like

This anonymized account combines observations from several iterations. The numbered models are illustrative, not a ranking or a controlled comparison.

![The same work package passes between models. Independent review rejects insufficient evidence, then accepts a corrected candidate; only then does the backlog move forward.](../assets/model-handoff-loop.svg)

| Stage | What happened | What carried forward |
| --- | --- | --- |
| Model 1 · EXECUTE | Produced a candidate and a passing automated run. Independent review still found gaps in the implementation and in what the tests actually proved. | The previous accepted baseline stayed put. The exact candidate, findings, and unchanged criteria were recorded. |
| Model 2 · EXECUTE | Picked up the same package from the repository and identified the outstanding issues. An attempt spent too long inspecting files and stopped without a reviewable correction. | No backlog advancement. The findings remained available for the next executor without a human reconstructing the conversation. |
| Model 3 · EXECUTE | Produced a corrected candidate and reproducible evidence, including checks that directly exercised the reviewer’s findings. | The independently reproduced result, not the executor’s summary, supported ACCEPT for that candidate and scope. |
| PROGRESS → PLAN | Recorded independent acceptance, reconciled the baseline and backlog, and moved on to the next deliverable capability. | Unresolved decisions and release restrictions stayed explicit. Internal acceptance did not grant release approval. |

## What we learned

- **Change the executor, not the standard.** Keep the same EXECUTE wording and acceptance criteria. Compare time and cost to independent acceptance, including retries and review. A fast start, a long tool log, and a green run measure different things.
- **Make the repository the handoff.** Pin the candidate, consolidate findings, and record the commands and results that matter. The next model should be able to start from those records without a transcript or custom coaching.
- **Treat REJECT as a return path.** Send the same package back to EXECUTE, fix the underlying issue, and return to independent REVIEW. A passing gate can coexist with a missing assertion or an unreliable fixture. Acceptance requires both product correctness and verification reliability.
- **Escalate decisions, not implementation.** When a genuine authority blocker appears, record the exact human decision needed and continue safe, unaffected work. Resume EXECUTE after the decision; return to PLAN first only if the approved scope or acceptance criteria change. A human decision is not independent ACCEPT.
- **Advance only after ACCEPT.** PROGRESS records acceptance and moves the baseline and backlog forward. It does not waive release blockers or reopen accepted decisions without material evidence.

The observed result is modest but useful: different models could enter the same loop, and independent review held the same bar. It does not establish that every model can deliver the same work. The product can get more complex without adding another command to steer it.

[Operating guide](../GUIDE.md) · [Start here](../START.md)

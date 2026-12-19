# Desk: carry the work, not the chat

Desk is a small, versionable entry point at `desk/START.md`. It tells the next session what to do, what to read, and which commit and criteria it is working against. Start with one page and links. Desk is not a fifth stage, an authority, a security boundary or a replacement for the package, delivery state, or independent review.

## Setup and lifecycle

A new repository starts with an [idle Desk](desk/START.md). In an existing repository, copy the [template](templates/DESK.md), or use an equivalent one-page entry point. Align it with [delivery state](delivery/STATE.json). Do not copy previous conversations, raw logs, or entire specifications into it. If Desk and the authoritative records disagree, resolve the mismatch before acting.

| When | Update the Desk | What to run |
| --- | --- | --- |
| PLAN prepares a work package | Set the baseline, package revision, intended outcome, non-goals, applicable source and test links, and the next action. | The normal [PLAN](prompts/02-plan.md). |
| First execution | Open Desk. Inspect named code and tests, iterate on targeted checks, then run all mandatory gates. Persist the candidate and evidence in the repository and link them from Desk. | The Desk pointer plus fixed EXECUTE, below. |
| Independent REVIEW | Follow the package, candidate and evidence links, then inspect further as necessary. Link the authoritative verdict for the exact candidate and criteria revision, without deleting prior reviews. | The normal [REVIEW](prompts/04-review.md), by an independent reviewer. |
| REJECT | Keep the same package and accepted baseline; update the link to the latest reviewer findings. Repair related findings together; do not make a new task. | Fixed EXECUTE only, then REVIEW. In a fresh session, attach or open Desk as context rather than rewriting the prompt. |
| Authority blocker | Link the recorded decision request, accountable authority, affected work and exact resume point. | Resume the blocked stage after a decision. If approved criteria or scope change, update them in PLAN first. The decision is not acceptance. |
| ACCEPT | Verify and record acceptance, update the baseline and backlog, preserve obligations, and compare the user outcome. Retire only old active pointers, leaving Desk idle until the next PLAN. | The normal [PROGRESS](prompts/05-progress.md), then PLAN if a next package is selected. |

An agent can read beyond Desk when a specific question requires it. Security controls, independent scrutiny and required verification do not change. Check scope, criteria and authority before claiming completion. Never treat a green gate or a human scope decision as an independent verdict.

## Copy-ready execution

**First EXECUTE of each package:** the first line is a pointer, not a change to the command.

```text
Start from desk/START.md and follow the Desk workflow for the active work package. Do not advance to the next task.

Execute the active work package end-to-end. Autonomously implement, test, diagnose and correct issues, including outstanding independent review findings. Preserve approved architecture, security and product requirements. Persist the execution report and reproducible verification evidence. Continue until ready for independent acceptance or a genuine authority blocker is identified.
```

**After REJECT:** use the unchanged command. In a fresh session, make `desk/START.md` available as session context before sending it.

```text
Execute the active work package end-to-end. Autonomously implement, test, diagnose and correct issues, including outstanding independent review findings. Preserve approved architecture, security and product requirements. Persist the execution report and reproducible verification evidence. Continue until ready for independent acceptance or a genuine authority blocker is identified.
```

## Worked example: draft export

PLAN sets Desk to the active draft-export package with a link to the approved requirement for exporting one draft and the test for an empty draft. EXECUTE links a candidate and its evidence. REVIEW reproduces an unexpected empty-file result and records REJECT. Link that review in Desk; the next agent opens the linked finding and regression test without needing the previous chat or a hand-written debugging prompt. After the corrected candidate receives independent ACCEPT, PROGRESS records its verdict, retires the active pointers, and PLAN later fills Desk for the next capability. This is an illustration, not additional policy.

## Why this may improve throughput

Fixed commands express the stage. Desk supplies the changing inputs. The first executor starts from the approved outcome rather than reconstructing context; remediation targets recorded findings rather than repeating discovery; verification starts from the same pin and criteria. One shared pointer also makes stale assumptions visible.

Measure time to the first testable change, human handoff effort, elapsed time and retries through independent acceptance. When reporting token or cost differences, count execution and review separately, distinguish cached and uncached input, and keep model, starting commit, scope and tool settings comparable. A good handoff is useful even if token or cost savings have not been established.

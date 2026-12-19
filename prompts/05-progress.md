# 05 — PROGRESS

Verify and record the independent acceptance. Reconcile the repository baseline, task registry and product roadmap. Identify the next highest-value deliverable product capability. Preserve unresolved authority decisions and release blockers. Do not reopen accepted decisions without material evidence.

Before selecting the next capability, compare the observed user outcome with the agreed baseline and target. Record what the evidence shows and what remains unknown. Use that comparison to decide whether to build, improve, or measure next.

## Operating guidance

With Desk, keep the same active package and refresh the review pointer on REJECT. Only after recording a verified ACCEPT, remove obsolete active pointers and set `desk/START.md` to IDLE until PLAN prepares the next work package. Do not clear canonical notes, evidence or open blockers.

Read AGENTS.md and the latest authoritative review for the exact active candidate. Verify reviewer authority, independence, candidate SHA, and criteria revision. Use the independent review record as the basis for progress; an execution report, passing check, or READY FOR REVIEW status does not authorize it.

- **ACCEPT:** Continue with PROGRESS below.
- **REJECT:** Do not advance the backlog. Return control to EXECUTE with the existing package and review findings. Do not mark the capability DONE, change the accepted baseline, or pick the next capability.
- **Authority blocker:** Do not advance the backlog. Record the human decision needed and the stage to resume.
- **No verified verdict and no authority blocker:** Return to REVIEW. Do not treat silence or an unrelated verdict as acceptance.

Only on ACCEPT record DONE, safely integrate accepted implementation without unreviewed changes, preserve unrelated work and record accepted baseline SHA. If integration changes implementation, obtain affected verification and independent acceptance first. Carry durable findings forward in their canonical records, with evidence or open questions and a link to any superseded revision. Do not treat engineering acceptance as approval to change product rules. Update backlog, baseline and milestone status; preserve release blockers and evidence limitations. Select next highest-value deliverable capability, clear active package/candidate/review pointers after archiving references, set PLAN. Do not prepare next package here or reopen accepted decisions without material evidence. If no remaining capability, report milestone and human decision needed. No deployment.

After ACCEPT, keep the current-state entry point short: retain the accepted baseline, next capability, authoritative decision links, and unresolved blockers. Fold durable findings into canonical records. Mark obsolete working notes superseded and keep them out of the default reading path. Preserve candidate-bound review and reproducible evidence; check active references and gate inputs before moving anything. PLAN, not PROGRESS, writes the next package's reading list.

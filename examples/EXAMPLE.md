# Worked example: appointment reminders

This fictional scenario illustrates the method. It does not prescribe a stack, and the checks below are proposed, not executed results.

## From raw idea to the first package

**Raw idea:** “Could reminders reduce missed appointments?” Clinic staff are the initial users. Their current alternative is calling patients manually. Check appointment and missed-visit counts without collecting new personal data, and ask staff how often they make reminder calls. Agree a threshold and a stop rule before deciding to build. This example assumes that the problem was validated and that the product owner approved the following slice.

**Definition and setup:** Staff can schedule a fictional appointment and see the result of sending one reminder. No live patient data, bulk campaigns, or dashboards. Compare adapting an existing scheduler with a small standalone implementation. Assume approval to reuse the existing scheduler and use a sandbox sender. Establish a local start command and a test entry point without implementing the reminder journey yet.

**First PLAN — `REM-001`:** A staff member schedules a fictional appointment through the existing interface. With a fixed clock, the reminder becomes due and reaches the sandbox recipient once. The staff interface shows the sandbox delivery outcome after reload. The same journey run before the reminder is due sends nothing; rerunning the due job does not send a duplicate. Persist these checks and their expected results in the package against the setup revision before writing product code.

**First EXECUTE:** Implement the slice and record the observed journey and negative checks against one Git candidate. Sandbox evidence cannot establish live delivery. Have an eligible non-author verify the candidate in REVIEW. Only an independent ACCEPT lets PROGRESS record the first accepted baseline and pick opt-out as the next capability.

## Plan the next capability

**Outcome:** A recipient who opts out stops receiving future reminders.
**Scope:** Record opt-out, suppress future sends, and record a minimal audit event.
**Non-goals:** A CRM, bulk campaigns, and adding a second messaging provider.
**Acceptance:** When opt-out is committed before the provider handoff, the reminder is suppressed and the operator sees the correct status. If the handoff wins, later opt-out affects future sends; it does not pretend to recall a message already handed off. Check normal send, duplicate opt-out, and both orderings with synthetic data.

## Execute, review, progress

- **Execute:** Suppose the report for candidate A claims both orderings work, but the test output shows only opt-out winning. The report is a claim; the output supports one ordering, not both.
- **Review:** The independent reviewer records REJECT for A: the provider-handoff-first ordering is unproven. EXECUTE addresses the finding in the same package and records fresh evidence for candidate B. The reviewer checks both orderings, the visible status, and the audit event against B before accepting it.
- **Progress:** Only a recorded ACCEPT for B can move the baseline and open the next outcome. No new package, relaxed criterion, or routine human intervention is needed to resolve the rejection.

## What the repository should remember

This example uses fictional revisions and evidence labels. In a real repository, pin each referenced revision and link to the actual observations.

| Atom | Statement | Source and authority |
| --- | --- | --- |
| `KA-REM-HANDOFF@1` (Concept) | Provider handoff means the provider has accepted the reminder for sending. It does not mean delivery to the recipient. | Defined in the product contract; not a delivery observation. |
| `KA-REM-OPTOUT@1` (Invariant) | If opt-out commits before provider handoff, suppress the reminder. If handoff wins, opt-out applies to future sends only. | Approved for this hypothetical slice; links to the concept above. Approval sets the rule but does not prove the implementation. |

PLAN links both revisions rather than copying the rule. For candidate A, the observation covers only one ordering, so the rule is not shown to hold in both. The reviewer rejects A on that gap. Candidate B's evidence covers both, and the independent review checks them. PROGRESS keeps the same atom identities and records the scoped evidence for B without rewriting the approved rule or erasing what was missing for A.

Live patient data and sending require separate privacy and release decisions.

# Worked example: appointment reminders

This fictional scenario illustrates the method. It does not prescribe a stack, and the checks below are proposed, not executed results.

## Discover and establish

Clinic staff want fewer missed appointments. First validate that missed appointments are frequent enough to matter, and that reminders would help. Agree a threshold and a stop rule before a small, consented trial.

The first working journey is simple: staff schedule an appointment, a sandbox recipient receives one reminder, and the interface shows the delivery outcome. No real patient records or live messaging are required for verification.

## Plan

**Outcome:** A recipient who opts out stops receiving future reminders.
**Scope:** Record opt-out, suppress future sends, and record a minimal audit event.
**Non-goals:** A CRM, bulk campaigns, and adding a second messaging provider.
**Acceptance:** When opt-out is committed before the provider handoff, the reminder is suppressed and the operator sees the correct status. If the handoff wins, later opt-out affects future sends; it does not pretend to recall a message already handed off. Check normal send, duplicate opt-out, and both orderings with synthetic data.

## Execute, review, progress

- **Execute:** Suppose the report for candidate A claims both orderings work, but the test output shows only opt-out winning. The report is a claim; the output supports one ordering, not both.
- **Review:** The independent reviewer records REJECT for A: the provider-handoff-first ordering is unproven. EXECUTE addresses the finding in the same package and records fresh evidence for candidate B. The reviewer checks both orderings, the visible status, and the audit event against B before accepting it.
- **Progress:** Only a recorded ACCEPT for B can move the baseline and open the next outcome. No new package, relaxed criterion, or routine human intervention is needed to resolve the rejection.

Live patient data and sending require separate privacy and release decisions.

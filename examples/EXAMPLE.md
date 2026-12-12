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

- **Execute:** Implement the slice and record the exact Git candidate, command outcomes, and limitations. Keep the approved boundary between opt-out and provider handoff explicit.
- **Review:** A non-author checks evidence for both orderings, the visible outcome, and minimal audit content. Record the decision against that exact candidate.
- **Progress:** After acceptance, update the baseline and select the next outcome, such as retrying transient failures without sending duplicates. If rejected, repair the related defects before selecting new work.

Live patient data and sending require separate privacy and release decisions.

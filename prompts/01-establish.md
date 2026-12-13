# 01 — Establish engineering setup

Read AGENTS.md, START.md, the approved product contract, decisions, and delivery state. Verify explicit approvals and the selected first user outcome. If an essential decision is missing, record the exact blocker and resume point rather than adopting an unapproved default.

Initialize Git if absent and preserve existing changes. Reuse existing setup. Establish only what's needed for the approved journey: local build, run and test commands, configuration without secrets, a dependency lock where applicable, minimal boundaries and risk-appropriate controls. Record the fast and complete clean-checkout gate commands in engineering/BASELINE.md. Identify checks still to be implemented or verified; do not claim a green product gate for setup alone.

Record the setup revision and next capability. Leave the accepted baseline unchanged (none for a new product) and set stage PLAN. Do not implement the user journey or start REVIEW here. **02 — Plan** persists the first work package; **03 — Execute** implements and verifies it. **05 — Progress** records the first accepted baseline only after an eligible independent ACCEPT.

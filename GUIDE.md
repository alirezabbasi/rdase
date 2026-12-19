# RDASE operating guide

RDASE is an approach for building software products with one or more AI models. Apply the smallest amount of process that makes the work reviewable. The product repository is the durable reference, not a particular assistant session.

## 1. Discover before building
Start with a user, painful job, current alternative, frequency, willingness to pay or measurable internal value. Separate observations from assumptions. Define one cheap validation experiment, success threshold and stop/pivot rule. If evidence is weak, build a prototype or interview users rather than committing to a platform. Record constraints and non-goals in PRODUCT.md. An internal tool can use time saved, errors avoided and adoption rather than revenue.

## 2. Define the product and choose technology
Record the target user, measurable outcome, MVP, first journey, and non-goals in the product contract. Put the first outcome in the backlog once approved. Discovery, definition, and technology selection may happen in one conversation; keep observations, proposals, and actual decisions distinct.

Compare at least two credible options (including buy/reuse/no-build where relevant). Select the simplest stack supporting actual deployment, team skills, latency, data residency, licensing, cost, operations and expected scale. Evaluate existing libraries and reference products; inspect license boundaries and attribution, never port proprietary code without permission. Record options, tradeoffs, rejected alternatives, reversibility and human approval in DECISIONS.md. Do not treat a suggested stack as approved. No mandatory database, queue, frontend or cloud. Use modular boundaries when useful, not distributed services by default.

## 3. Establish a walking skeleton
Use [Establish](prompts/01-establish.md) to initialize Git if absent and set up only what the approved journey needs: build, local start, tests, configuration without secrets, a dependency lock where applicable, and proportionate trust boundaries and controls. Record setup commands and any missing checks in engineering/BASELINE.md. Setup is not an accepted baseline.

Run the ordinary delivery loop for the very first slice. PLAN pins the starting revision (label it setup, not an accepted baseline), scope, criteria, and how to verify them. EXECUTE builds one thin journey through the real interface and persistence if needed. Explicitly label mocks and distinguish the behavior they prove from live integration. Independent REVIEW decides acceptance on the exact candidate; PROGRESS records the first accepted baseline before feature expansion. Keep release readiness separate.

## 4. Product roadmap
Milestones: validated problem -> walking skeleton -> core product -> internal alpha -> pilot readiness -> bounded customer pilot -> commercial release -> expansion. Each milestone has observable exit conditions. Do not add future platform capabilities to MVP. Backlog entries are vertical user outcomes, not layers. Map dependencies; distinguish true implementation dependencies from release gates. Resolve cycles by joint evidence or explicit authority, not by falsifying status. Prioritize value, risk reduction and dependencies. Keep one active package unless independent worktrees and integration plan justify parallelism.

## 5. Delivery loop

Use [Knowledge Atoms](engineering/KNOWLEDGE.md) for concepts, invariants, decisions, or observations the next capability will need. Link the relevant revisions from the work package, keep claims and evidence separate, and carry durable learning forward after acceptance. Use existing repository records rather than a parallel knowledge store.

PLAN: inspect accepted baseline and existing work, select one coherent capability, define scope/non-goals, behavior, security, migration impact and executable acceptance. Persist package and exact criteria before implementation. EXECUTE: implement end-to-end, run focused tests while iterating, then complete gate, commit coherent changes and pin SHA. REVIEW: independent non-author checks actual code and reproducible evidence, tests adversarial cases, records ACCEPT/REJECT. PROGRESS: record acceptance, integrate without unreviewed changes, update baseline/backlog, choose next capability; PLAN prepares next package. Rejection returns to EXECUTE, not to new architecture planning. Authority blocker records exact decision and resume stage. If scope changes, update package with approval and re-review affected criteria.

### Decide what to do next using product outcomes

Independent REVIEW establishes whether the capability meets its approved criteria. PROGRESS asks whether the observed outcome for users moved toward the roadmap target. Compare the same outcome with its agreed baseline and target, and record the evidence and unknowns. An accepted capability can have an unmeasured impact; keep the acceptance and record the impact as unknown. Use the comparison to decide whether to build the next capability, improve the current outcome, or measure it first.

### Keep the next package's reading list short

The repository remembers more than the next agent needs to read. Start from the current delivery state and active package, not the archive. In PLAN, add a short **Start here** list: approved criteria, applicable canonical decisions or contracts, and source and test entry points. Open older material only when a specific criterion, dependency, finding, or question calls for it.

After ACCEPT, PROGRESS carries lasting decisions and unresolved blockers forward. Mark retired working notes as superseded, link their replacements, and take them off the default reading path. Preserve the accepted candidate, independent review, reproducible evidence, and their references. Move retired material only once active links, tools, and verification gates are checked. This is part of PROGRESS, not a new stage.


## 6. Verification

An execution record says what the implementer claims. Verification evidence shows what was observed for each material acceptance criterion on the pinned candidate. The independent reviewer checks that evidence against the approved criteria and records the decision. Missing, mismatched, or inconclusive evidence leaves a criterion unproven; do not infer acceptance from the report or a green summary.

Fast gate should be cheap enough to run frequently (measure, do not mandate arbitrary seconds). Full gate builds prerequisites from clean checkout and executes every mandatory check, fails on missing checks, includes relevant contract, integration, browser, authorization, migration and concurrency tests. Use actual user journeys where appropriate. Tests should verify negative paths, no unauthorized state changes, audit persistence and invariants under concurrency. Coverage is a diagnostic, not proof. For database upgrades test supported starting versions and clean install, record actual versions and privileges. Do not reuse stale evidence unless candidate impact is demonstrably absent. Pin evidence to SHA, environment, commands and exit status; store sanitized logs or durable references and hashes. A report outside candidate is acceptable if independently bound to it; do not claim report was in tested tree.

### Desk: one entry point, not another record

Use [Desk](DESK.md) to connect the active state to the exact package revision, source and test entry points, evidence, and latest independent verdict. PLAN populates it, EXECUTE and REVIEW keep references current, and PROGRESS retires them after acceptance. Keep links, not copied documents. Desk reduces repeated orientation and manual handoff; measure end-to-end effects rather than assuming savings.

## 7. Authority and security
Human approval is required for product scope, stack, material architecture/security changes, costs, data handling, legal/licensing and release. Routine implementation is delegated. Separate ordinary resource-scoped authorization from privileged approval ceremonies; preserve approved boundaries and dual control where required. Validate source and destination under appropriate locks; avoid check-then-act races. Denial audit must survive rollback where required, without unauthorized business mutations. Do not assume one project's controls apply to all products. Define policy before implementing sensitive defaults. Release requires explicit operational/security readiness, rollback, backup restore, monitoring, support and applicable legal approvals; engineering ACCEPT is not release permission.

## 8. Recovery without bureaucracy
If stuck, inspect root cause: overbroad scope, architecture mismatch, missing policy, slow tests, reviewer independence, circular dependencies or model limitations. Consolidate related fixes, not one package per symptom. Prefer incremental debt extraction when touching a capability; preserve existing behavior and migrations. If repeated same-class failures, use stronger model or independent test design. Never close a task by changing acceptance criteria silently. Do not invent a permanent recovery program for a local defect.

## 9. Model selection
Choose models by accepted capability cost, elapsed time, rework and human intervention, not token price alone. Planner and implementer may be the same model in separate roles; reviewer must be independent of implementation and acceptance oracle authorship. Compare on a real bounded slice if uncertain. No vendor or model is required. Keep context in repo, not chat history.

## 10. Repository map
AGENTS.md: agent rules. product/IDEA.md: raw input. PRODUCT.md: product contract. engineering/DECISIONS.md: approved decisions. BASELINE.md: build/test/architecture/security summary. delivery/BACKLOG.md: ordered outcomes. STATE.json: active pointer. templates/: copy only when needed. prompts/: lifecycle commands. examples/: illustrative, not normative. scripts/: optional bootstrap consistency check. Add source, tests and CI only after stack approval. Do not create duplicate tracking systems.

## 11. Human dashboard
At milestone boundaries inspect accepted capabilities, first-pass acceptance, lead time, rework, human intervention, actual user adoption, customer feedback and commercial outcomes. Keep metrics lightweight. A rejection that catches a real gap is useful. Track how much rework and human intervention it takes to reach acceptance without weakening the criteria. A green build without a usable journey is not a product milestone.

# Knowledge Atoms

A **Knowledge Atom** is one consequential, reusable statement with a stable identity. It can express what a term means, what the product intends, what must hold, what was decided, or what was observed. It should still make sense if the code, editor, or AI model changes. Keep an atom when forgetting it would change a future decision, implementation, or test.

A **Concept** is an atom that defines a domain term and its boundaries. Note an alias or a counterexample only if it prevents real confusion. A concept can be named before its behavior is approved. For example, “provider handoff” identifies an event; a separate invariant says what must happen if opt-out precedes that event.

## Minimum useful record

- **Identity and revision:** Use a stable ID unique within the project. Refer to a specific revision in packages, evidence, and reviews; a Git commit plus a file and heading can pin it. Preserve old committed revisions. Keep the ID when refining the same subject; use a new ID for a different statement and link the relationship.
- **Statement and scope:** Write one proposition, its kind, and where it applies. Separate intended rules and decisions from observations and inferences. Code can show what exists; it cannot tell you what was originally intended or what was authorized.
- **Source and evidence:** Link to the origin and, when available, the observations or checks that support or contradict it. A behavior claim is verified only within the tested scope, candidate, and environment. Say what is unknown or disputed. For imported or inferred knowledge, note the origin and who recorded it when that is material.
- **Authority and history:** For a decision or rule, identify its owner and link to approval, or mark it proposed. Approval is not proof; a verified observation is not permission. If the statement changes, record what supersedes the older revision. Record when it was learned and when it applies separately if the distinction matters.

Use existing product docs, decision records, or evidence files as the canonical home. Markdown and Git are enough. Use the [optional template](../templates/KNOWLEDGE-ATOM.md) when a block or table in an existing record is not enough. Do not copy the same statement into a second registry; link it. Use relationships such as `defines`, `constrains`, `supports`, `contradicts`, or `supersedes` only when they help someone navigate or make a decision.

## Use it in the existing loop

| Stage | What changes |
| --- | --- |
| Plan | Read and pin the relevant atom revisions. Treat conflicts and unknowns as questions to resolve, not requirements to guess. |
| Execute | Link what changed and what was observed to the relevant atom and candidate. Propose corrections; do not silently rewrite approved intent to match the code. |
| Review | Compare intent, implementation, and evidence. Record contradictions or unsupported claims. Review acceptance stays bound to the exact candidate. |
| Progress | After independent ACCEPT, carry forward only the durable learning and its sources. Keep evidence gaps visible and preserve earlier revisions. Apply changes to approved rules only with the appropriate authority. |

This is a way to make the repository useful to the next human or model, not an extra approval stage. Do not atomize the whole project, require a graph or database, or add a runtime. Start with one or two concepts or invariants that affect the current capability. A useful check: can a fresh collaborator find the rule, why it applies, and the evidence or open question without needing the old conversation? See the [worked example](../examples/EXAMPLE.md#what-the-repository-should-remember).

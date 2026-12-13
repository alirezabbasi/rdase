# Quickstart

Use RDASE in a new product or adopt it for one bounded capability in an existing product. Work in your normal repository and editor. You do not need to install an RDASE runtime.

## From idea to first accepted journey

1. Record a few lines in [IDEA.md](product/IDEA.md): user, problem, evidence, and constraints. Mark unknowns explicitly.
2. With an AI assistant that can read the relevant repository files, use [00 — Bootstrap](prompts/00-bootstrap.md). Validate the need, identify what not to build, and compare the smallest credible options. Do not implement yet.
3. Record only the human decisions that matter: intended user, scope, cost, stack, and material risk. If the need is unproven, run the smallest useful validation experiment.
4. Use [01 — Establish](prompts/01-establish.md) to deliver one thin user journey through the real interfaces the product needs. Identify any mocks. Have an eligible non-author review the candidate using [04 — Review](prompts/04-review.md), then record acceptance using [05 — Progress](prompts/05-progress.md).
5. Repeat the loop below. In an existing product, start from its current accepted baseline and skip initial scaffolding that already exists.

## The recurring loop

| Situation | Next prompt |
| --- | --- |
| Next capability selected | [02 — Plan](prompts/02-plan.md) |
| Work package ready | [03 — Execute](prompts/03-execute.md) |
| Candidate pinned with verification evidence | [04 — Review](prompts/04-review.md) |
| Independent ACCEPT for the exact candidate | [05 — Progress](prompts/05-progress.md) |
| Independent REJECT | [03 — Execute](prompts/03-execute.md), addressing related findings together |
| Human decision required | Record the decision, then resume the blocked stage |
| Accepted baseline being considered for release | [06 — Release readiness](prompts/06-release-readiness.md) |

One model can plan and implement. Using the same model family for review is possible only if the reviewer is genuinely independent of implementation and acceptance-evidence authorship; a fresh chat alone is not proof. If independence or authority cannot be shown, obtain an eligible human review or keep the package pending.

Treat the execution report as a handoff, not an acceptance record. When review finds a gap, stay with the same package and address related findings together. Bring in a human for a real authority decision, not to relay routine findings.

If the first capability turns on a term, rule, or assumption someone could misunderstand, record it as a [Knowledge Atom](engineering/KNOWLEDGE.md) in the existing product or engineering docs and link it from the package. Start with one, not a catalog.

Measure accepted user outcomes, lead time, rework, and human effort rather than commit count or document volume. Use adoption, customer feedback, or commercial outcomes when you have real data. See the [guide](GUIDE.md) and [example](examples/EXAMPLE.md).

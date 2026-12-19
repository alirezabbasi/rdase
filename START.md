# Quickstart

Open your product repository with an AI model and start with what you know. For a new product, a few lines are enough. Keep the work and decisions in the repository so the next session can resume without the original chat. No RDASE runtime is required.

## From idea to first plan and execution

| Step | What you do with the model | What you keep in the repository |
| --- | --- | --- |
| 00 · Idea | Describe the idea, even if it is rough. Who might use it and what should get better? | A few lines in [IDEA.md](product/IDEA.md). Mark unknowns instead of guessing. |
| 01 · Product discovery | Use [00 — Bootstrap](prompts/00-bootstrap.md). Check the user, problem, current alternative, and expected value. If an assumption could invalidate the idea, agree on the cheapest useful check. | Evidence, assumptions, and the validation threshold or stop rule in [PRODUCT.md](product/PRODUCT.md). |
| 02 · Product definition | Still in Bootstrap, agree on the target user, MVP, non-goals, and the **one** journey that should work first. Defer the rest. | The approved scope in [PRODUCT.md](product/PRODUCT.md) and the first outcome in [BACKLOG.md](delivery/BACKLOG.md). |
| 03 · Technology selection | Compare credible options against that journey and its constraints. Pick the simplest workable option and get explicit approval before adopting it. | The choice, tradeoff, and approval in [DECISIONS.md](engineering/DECISIONS.md). |
| 04 · Engineering bootstrap | Use [01 — Establish](prompts/01-establish.md) to set up only what is needed to build, run, and verify the journey. | Minimal setup and verification commands in [BASELINE.md](engineering/BASELINE.md), still marked **not accepted**. State is `PLAN`. |
| 05 · Walking skeleton | Use [02 — Plan](prompts/02-plan.md) to define the first end-to-end slice and how to prove it works. Then use [03 — Execute](prompts/03-execute.md) to build it and collect evidence. | One active work package before product implementation; afterward, a pinned candidate and evidence for the same criteria. |
| 06 · Independent acceptance | Use [04 — Review](prompts/04-review.md) on that candidate. On ACCEPT, [05 — Progress](prompts/05-progress.md) records the first accepted baseline and selects the next outcome. On REJECT, EXECUTE fixes the same package and REVIEW checks it again. | A candidate-bound verdict and, only on acceptance, the first accepted baseline. Engineering acceptance is not permission to release. |

The lifecycle numbers describe the journey, not seven new prompts or gates. Keep discovery, definition, and technology selection together when the evidence and approvals are already clear. If a necessary decision is missing, record just that blocker and where to resume. In an existing product, reuse what's already approved and start at PLAN if you have an accepted baseline.

**Ready for the first EXECUTE?** One named user can complete one thin journey; scope and material decisions are approved; the work package says what must happen, what must not happen, and how to verify both. A screen, an API that runs by itself, or a green build is not the first product outcome.

## Start a session with Desk

[Desk](desk/START.md) holds links for one active package. PLAN fills it; add the Desk line from the [usage guide](DESK.md#copy-ready-execution) only before the first EXECUTE. After REJECT, link the latest findings in Desk and reuse the unchanged EXECUTE command; in a fresh session, supply Desk as context. After ACCEPT, PROGRESS records the durable outcome and leaves Desk idle for PLAN.

## The recurring loop

| Situation | Next prompt |
| --- | --- |
| First skeleton or next capability selected | [02 — Plan](prompts/02-plan.md) |
| Work package ready | [03 — Execute](prompts/03-execute.md) |
| Candidate pinned with verification evidence | [04 — Review](prompts/04-review.md) |
| Independent ACCEPT for the exact candidate | [05 — Progress](prompts/05-progress.md) |
| Independent REJECT | [03 — Execute](prompts/03-execute.md), addressing related findings together |
| Human decision required | Record the decision, then resume the blocked stage |
| Accepted baseline being considered for release | [06 — Release readiness](prompts/06-release-readiness.md) |

One model can plan and implement. Using the same model family for review is possible only if the reviewer is genuinely independent of implementation and acceptance-evidence authorship; a fresh chat alone is not proof. If independence or authority cannot be shown, obtain an eligible human review or keep the package pending.

If the first capability turns on a term, rule, or assumption someone could misunderstand, record it as a [Knowledge Atom](engineering/KNOWLEDGE.md) in the existing product or engineering docs and link it from the package. Start with one, not a catalog.

Measure accepted user outcomes, lead time, rework, and human effort rather than commit count or document volume. Use adoption, customer feedback, or commercial outcomes when you have real data. See the [guide](GUIDE.md) and [example](examples/EXAMPLE.md).

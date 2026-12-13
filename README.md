# RDASE

**Repository-Driven Agentic Software Engineering** is a way to build software products efficiently and reliably with one or more AI models. The repository holds the product intent, decisions, code, tests, and evidence. Humans own consequential decisions; models can plan, implement, or assist in review within that scope.

RDASE is an approach, not an application, framework, or orchestration tool. No agent platform, model provider, package manager, or technology stack is required. This repository publishes the method and provides optional prompts, templates, and an example you can adapt.

![RDASE operating model: humans set direction; Plan, Execute, Review, and Progress share a repository that retains code, decisions, tests, and evidence as the product evolves.](assets/rdase-operating-model.webp)

Open the repository with an AI model and build from there. As models improve, they can take on more of the work that once needed specialized tools. RDASE keeps the method independent of those tools: the model can change, while the repository retains the product decisions, code, tests, and evidence.

Preserve reusable product knowledge as [Knowledge Atoms](engineering/KNOWLEDGE.md): small, versioned statements that make intent, evidence, and authority explicit and survive a change of model or implementation.

## Build first

**Build the smallest thing a user can actually use. Learn from it. Build the next thing.**

Do enough discovery to choose a real user problem, then start building. Keep the engineering and process as simple as the product allows. Add complexity only when a real product need, risk, or constraint calls for it. Put new ideas in the backlog instead of expanding the work already under way.

Models and tools will change. The method stays the same: deliver something useful, check that it works, and let what you learn guide the next step.

## The loop

| Step | Output |
| --- | --- |
| Plan | One user-visible capability with scope and observable acceptance criteria |
| Execute | A pinned Git candidate and reproducible evidence |
| Review | An independent decision tied to the exact candidate and criteria |
| Progress | An updated baseline and the next highest-value capability |

> Execution reports are claims. Verification evidence supports those claims. Independent review determines acceptance.

Success is not the absence of rejections. It is the ability to reach acceptance without lowering the quality bar or relying on repeated human intervention.

A rejection returns to execution with consolidated findings. A missing human decision pauses only the work it affects. Engineering acceptance does not authorize deployment or release.

## 16 knowledge building blocks

![RDASE's MAZGA-inspired knowledge model, grouped into Meaning, Direction, Change, and Evidence.](assets/knowledge-building-blocks.svg)

| View | Building blocks |
| --- | --- |
| Meaning | Concept, Entity, Context, Relation |
| Direction | Intent, Constraint, Decision, Authority |
| Change | Actor, Behavior, State, Transition |
| Evidence | Assertion, Observation, Evidence, Artifact |

This is RDASE's lightweight adaptation of the MAZGA concept, not a required schema or an official MAZGA registry. Combine the building blocks you need: a requirement, for example, can express an **Intent** under a **Constraint** in a specific **Context**. See the [Knowledge Atom guide](engineering/KNOWLEDGE.md).

## Start with one capability

1. Read the [quickstart](START.md) and record the idea in [product/IDEA.md](product/IDEA.md).
2. Use [the bootstrap prompt](prompts/00-bootstrap.md) to validate the problem and identify decisions. Do not start implementation on unapproved assumptions.
3. Establish a small working end-to-end journey, then use the delivery loop. The [worked example](examples/EXAMPLE.md) traces one slice from intent to acceptance.

Use the [operating guide](GUIDE.md) for role separation, verification, risk, and release. [AGENTS.md](AGENTS.md) is a starter agent contract to adapt to your own project. See the [changelog](CHANGELOG.md) for version history and [contributing guide](CONTRIBUTING.md) to propose improvements.

RDASE was developed by Alireza Abbasi. **v0.1.0** is the initial public edition of the method; it does not prescribe a product stack.

## License

The documentation, prompts, templates, and example are available under CC BY 4.0. See [LICENSE.md](LICENSE.md) for attribution and scope. The optional helper script is [MIT-licensed](scripts/LICENSE).

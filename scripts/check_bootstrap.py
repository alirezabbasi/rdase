"""Check the published starter files; this is not a product acceptance gate."""
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "AGENTS.md", "README.md", "GUIDE.md", "START.md", "CHANGELOG.md",
    "CONTRIBUTING.md", "product/IDEA.md", "product/PRODUCT.md",
    "engineering/DECISIONS.md", "engineering/BASELINE.md",
    "delivery/BACKLOG.md", "delivery/STATE.json", "examples/EXAMPLE.md",
    "templates/DECISION.md", "templates/EXECUTION.md",
    "templates/PACKAGE.md", "templates/REVIEW.md",
    "DESK.md", "desk/START.md", "templates/DESK.md",
)
STAGES = {"IDEA", "BOOTSTRAP", "PLAN", "EXECUTE", "REVIEW", "PROGRESS", "BLOCKED"}
LINK = re.compile(r"!?\[[^\]\n]+\]\(([^\s)]+)\)")


def main():
    errors = [f"Missing file: {name}" for name in REQUIRED if not (ROOT / name).is_file()]
    for number in range(7):
        matches = list((ROOT / "prompts").glob(f"{number:02d}-*.md"))
        if len(matches) != 1:
            errors.append(f"Expected exactly one prompt for {number:02d}.")
    for path in ROOT.rglob("*.md"):
        rel = path.relative_to(ROOT)
        if any(part.startswith(".") for part in rel.parts):
            continue
        content = path.read_text(encoding="utf-8")
        for target in LINK.findall(content):
            link = urlsplit(target)
            if link.scheme or link.netloc or not link.path:
                continue
            resolved = (path.parent / unquote(link.path)).resolve()
            if not resolved.is_relative_to(ROOT) or not resolved.exists():
                errors.append(f"Broken local link: {rel}: {target}")
    try:
        state = json.loads((ROOT / "delivery/STATE.json").read_text(encoding="utf-8"))
        stage = state["stage"]
        if stage not in STAGES:
            errors.append(f"Unknown delivery stage: {stage}")
        if stage in {"EXECUTE", "REVIEW", "PROGRESS"}:
            pointer = state.get("active_package")
            package = (ROOT / pointer).resolve() if isinstance(pointer, str) and pointer else None
            if not package or not package.is_relative_to(ROOT) or not package.is_file():
                errors.append("Active package is missing or outside the repository.")
        if stage in {"REVIEW", "PROGRESS"} and not re.fullmatch(
            r"[0-9a-f]{40}|[0-9a-f]{64}", str(state.get("candidate_sha"))
        ):
            errors.append("Review or progress requires a full candidate SHA.")
    except (OSError, KeyError, TypeError, ValueError) as error:
        errors.append(f"Invalid delivery state: {error}")
    if errors:
        raise SystemExit("\n".join(errors))
    print("RDASE starter structure, local Markdown links and delivery state OK.")


if __name__ == "__main__":
    main()

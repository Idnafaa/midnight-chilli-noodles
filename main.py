"""Midnight Pantry Rescue: crispy chilli garlic noodles in 10 minutes.

The card is assembled from named sections — title, ingredients with
exact ratios, numbered steps, one pro tip — then validated against
the gate (600-950 characters, hard cap 1000, several lines) before
it is written to ``/output/entry.txt``.

Standard library only, no network, deterministic.
"""

import os
from pathlib import Path

TITLE = "CRISPY CHILLI GARLIC NOODLES (10 min, serves 1)"

INGREDIENTS = (
    "You need: 100g spaghetti or any noodles; 2 tbsp neutral oil; "
    "3 garlic cloves, sliced thin; 1-2 tsp chilli flakes; "
    "1 tbsp soy sauce; 1 tsp sugar; 2 tsp rice vinegar or lemon."
)

RATIO = "Ratio: 2 oil : 1 soy : 1 sugar : 2 acid, by spoon."

STEPS = [
    "1. Boil noodles in well-salted water until just shy of done. "
    "Save a mug of cooking water, drain.",
    "2. Warm oil on medium-low; fry garlic slowly to pale gold at "
    "the edges, ~2 min. Pale gold is sweet, brown is bitter.",
    "3. Off the heat, stir in chilli flakes 20 seconds to bloom "
    "without scorching.",
    "4. Add soy, sugar, vinegar. Toss in noodles + 3-4 tbsp cooking "
    "water; toss hard 30 seconds until glossy.",
    "5. Taste: more vinegar for brightness, pinch of sugar if "
    "chilli bites. Eat from the pan.",
]

PRO_TIP = (
    "Pro tip: starchy cooking water, added a spoon at a time while "
    "tossing, emulsifies the chilli oil into a clingy glaze, not a "
    "greasy puddle. No flakes? Black pepper + hot sauce works."
)


def build_card() -> str:
    lines = [TITLE, INGREDIENTS, RATIO, *STEPS, PRO_TIP]
    return "\n".join(lines)


def ensure_valid(card: str) -> None:
    if not 600 <= len(card) <= 950:
        raise ValueError(f"card is {len(card)} characters, want 600-950")
    if card.count("\n") < 5:
        raise ValueError("card must run across several lines")


def resolve_output() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    return Path(raw) if raw else Path("/output")


def main() -> None:
    card = build_card()
    ensure_valid(card)
    folder = resolve_output()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(card + "\n", encoding="utf-8")
    print(card)
    print(f"[{len(card)} characters]")


if __name__ == "__main__":
    main()

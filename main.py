#!/usr/bin/env python3
"""Write the iced matcha latte recipe entry."""
import os
from pathlib import Path

RECIPE = (
    "4g ceremonial matcha, 60g water at 80C, 10g sugar, 150g cold milk, "
    "100g ice. Sift matcha into a bowl, add 20g water and stir into a "
    "smooth paste. Add remaining 40g water, whisk in a fast zigzag 30 "
    "seconds until glossy microfoam forms. Fill a glass with ice, milk "
    "and sugar, stir well. Pour matcha slowly over the back of a spoon "
    "so it floats in a green layer. Tip: 80C, never boiling, or it turns "
    "bitter; matcha to water ratio is 1:15 for balance. Serve at once."
)


def main() -> None:
    # Gate is 1-500 chars; keep the recipe comfortably inside it.
    assert 460 <= len(RECIPE) <= 490, len(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Kefir Pancakes, Miso-Maple Butter.

Entry for make.fun's "One-Line Recipe for the Perfect Pancakes":
writes the one-line recipe to /output/entry.txt. The angle is
kefir for tang and lift with soda, finished with miso-maple
butter for a salty-sweet top.
"""

import os

RECIPE = (
    "120g flour:180ml kefir (2:3), egg, 20g butter, ½tsp soda, "
    "tsp sugar, salt; barely stir, rest 10min; medium-low ⅓-cup "
    "scoops, flip when bubbles pop and edges matte; finish under "
    "miso-maple butter."
)

REQUIRED = ("2:3", "soda", "rest 10min", "medium-low",
            "bubbles pop", "miso-maple")


def check(recipe):
    """Hold the line to the brief before anything is written."""
    assert "\n" not in recipe, "recipe must be one line"
    assert 1 <= len(recipe) <= 200, "recipe must fit the 200-char gate"
    for term in REQUIRED:
        assert term in recipe, f"recipe is missing {term!r}"
    return recipe


def main():
    recipe = check(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(recipe)
    words = len(recipe.split())
    print(f"wrote {len(recipe)} characters ({words} words) to {path}")
    print(recipe)
    print("all checks passed")


if __name__ == "__main__":
    main()

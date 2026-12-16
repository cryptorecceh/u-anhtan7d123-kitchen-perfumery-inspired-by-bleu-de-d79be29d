#!/usr/bin/env python3
"""Gate and negative tests for the Bleu-inspired kitchen perfume entry."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import main


def expect_problems(text, label):
    problems = main.validate(text)
    assert problems, f"{label}: expected problems, got none"
    print(f"negative ok ({label}): {problems}")


def run():
    recipe = main.RECIPE
    assert main.validate(recipe) == [], main.validate(recipe)
    assert 1 <= len(recipe) <= 800, len(recipe)
    assert abs(sum(main.AMOUNTS_G) - 50.0) < 1e-9
    assert abs(sum(main.AMOUNTS_G[:-1]) - 10.0) < 1e-9
    assert min(main.AMOUNTS_G[:-1]) >= 0.5, "smallest oil must be weighable"
    shares = main.pyramid_shares()
    assert shares["base"] > shares["heart"] > shares["top"], shares
    assert recipe.rsplit("\n", 1)[-1].startswith("Patch test:")
    print(f"ok: {len(recipe)} chars, pyramid {shares}")

    expect_problems("", "empty")
    expect_problems("   \n  ", "whitespace only")
    expect_problems(recipe + "x" * 100, "over 800 chars")
    expect_problems(recipe.replace("incense", "smoke"), "missing note")
    expect_problems(
        recipe.replace("Patch test:", "Note:"), "no patch-test ending"
    )
    print("all tests passed")


if __name__ == "__main__":
    run()

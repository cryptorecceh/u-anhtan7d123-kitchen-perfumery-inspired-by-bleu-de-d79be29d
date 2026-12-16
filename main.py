#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by Bleu de Chanel recipe.

Pure standard library. Writes the judged recipe text to /output/entry.txt
when that directory exists, otherwise to ./entry.txt for local testing.
The blend is built only from the public notes named in the brief; it is
not the proprietary formula.
"""

import os

# A 50.0 g batch at 20% fragrance oils: 10.0 g of oils carried in 40.0 g
# of perfumer's alcohol. The smallest amount is 0.5 g, so a home
# perfumer can weigh every part reliably on a 0.1 g kitchen scale, and
# the parts add up exactly to the stated total. The pyramid follows the
# brief: citrus and mint on top, grapefruit and ginger in the heart, and
# a heavier woody base of cedarwood, sandalwood and restrained incense.
# Layer shares of the oils step up cleanly: top 21%, heart 27%, base 52%,
# so the fresh opening never swamps the woody anchor it settles into.
RECIPE = """Cold Citrus, Warm Woods (inspired-by Bleu de Chanel, 50g)
Weigh oils (0.1g scale) into a dark bottle:
Top: lemon 1.6g, mint 0.5g (cold first spray).
Heart: grapefruit 2.0g, ginger 0.7g (warm sparkle).
Base: cedarwood 2.6g, sandalwood 1.8g, incense oil 0.8g (dry anchor; low incense whispers, not smokes).
Perfumer's alcohol 40.0g. Total 50.0g (20% oils).
1. Add base, heart, then top; swirl 30 seconds.
2. Add half the alcohol, swirl clear, add the rest; cap, shake gently 1 minute.
3. Macerate 14 days dark and cool; shake 5 seconds daily in week 1, then rest. Citrus settles into woods.
4. Rest 48 hours; decant to a spray bottle, leave sediment.
Too smoky next batch: incense 0.5g, sandalwood 2.1g.
Patch test: dab on inner forearm, wait 24 hours; do not wear if it itches or reddens."""

PUBLIC_NOTES = (
    "lemon", "grapefruit", "mint", "ginger",
    "cedarwood", "sandalwood", "incense",
)

# Oil amounts in grams, in the order the notes appear in RECIPE, then the
# perfumer's alcohol that carries them.
AMOUNTS_G = (1.6, 0.5, 2.0, 0.7, 2.6, 1.8, 0.8, 40.0)
TOTAL_G = 50.0
OILS_G = 10.0


def validate(text):
    """Return a list of problems; empty means the entry passes its gate."""
    problems = []
    if not 1 <= len(text) <= 800:
        problems.append(f"length {len(text)} outside 1..800 characters")
    if not text.strip():
        problems.append("text is only white space")
    lowered = text.lower()
    for note in PUBLIC_NOTES:
        if note not in lowered:
            problems.append(f"missing public note: {note}")
    if abs(sum(AMOUNTS_G) - TOTAL_G) > 1e-9:
        problems.append("ingredient grams do not add up to 50.0g")
    if abs(sum(AMOUNTS_G[:-1]) - OILS_G) > 1e-9:
        problems.append("fragrance oils do not add up to 10.0g (20%)")
    for marker in ("top:", "heart:", "base:", "macerate 14 days"):
        if marker not in lowered:
            problems.append(f"missing required part: {marker}")
    if "patch test" not in lowered.rsplit("\n", 1)[-1]:
        problems.append("must end with the patch-test safety note")
    return problems


def pyramid_shares():
    """Oil share per layer, so the balance can be checked, not eyeballed."""
    top = AMOUNTS_G[0] + AMOUNTS_G[1]        # lemon + mint
    heart = AMOUNTS_G[2] + AMOUNTS_G[3]      # grapefruit + ginger
    base = AMOUNTS_G[4] + AMOUNTS_G[5] + AMOUNTS_G[6]
    return {"top": top / OILS_G, "heart": heart / OILS_G, "base": base / OILS_G}


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    import sys

    if "--check" in sys.argv[1:]:
        problems = validate(RECIPE)
        shares = pyramid_shares()
        print(
            f"{'ok' if not problems else 'FAIL'}: {len(RECIPE)} chars, "
            f"oils {OILS_G:.1f}g of {TOTAL_G:.1f}g, pyramid "
            + ", ".join(f"{name} {share:.0%}" for name, share in shares.items())
        )
        if problems:
            raise SystemExit("invalid entry: " + "; ".join(problems))
        return
    problems = validate(RECIPE)
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE + "\n")
    print(f"wrote {len(RECIPE)} characters to {path}")


if __name__ == "__main__":
    main()

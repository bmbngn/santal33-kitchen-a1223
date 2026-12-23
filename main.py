#!/usr/bin/env python3
"""Santal-inspired kitchen formula (not Le Labo's formula).

Design rationale
----------------
This is an original, Santal-inspired woody-leather composition, not a
reconstruction of any commercial formula.  The structure follows the
classic top / heart / base pyramid, weighted heavily toward the base
because the character being evoked -- dry sandalwood, papyrus-like
cypriol, a whisper of leather -- lives in the dry-down, not the opening.

Arithmetic audit
----------------
Every gram figure printed in the entry comes from the weighed tuples
below, never from hand-typed prose, so the text cannot drift from the
maths.  Top (0.90 g) + heart (3.10 g) + base (14.00 g) = 18.00 g of
concentrate; adding 82.00 g of perfumer's alcohol gives exactly
100.00 g finished, i.e. an 18% concentrate (eau de parfum strength).
Inside the concentrate, the sandalwood accord -- Polysantol 3.60 g,
Ebanol 1.80 g, Australian sandalwood EO 1.50 g -- totals 6.90 g, which
is 38.3% of the concentrate: dominant, but leaving room for the
Ambroxan / Iso E Super diffusion pair (5.00 g combined) that gives
the scent its airy, skin-like radiance rather than a flat wood block.

Note families
-------------
Top: cardamom for a cool green-spice lift, violet leaf for the green,
slightly metallic leafiness.  Heart: orris butter and alpha-ionone
for powdery violet-iris softness, Hedione to keep the heart
transparent instead of dense.  Base: the sandalwood trio above,
Virginian cedarwood for dry pencil-shaving wood, cypriol for the
papyrus / smoky-earth facet, and a restrained 0.40 g of leather
accord -- enough to read as suede in the dry-down, not enough to
turn the blend into a leather fragrance.

Process reasoning
-----------------
Weighing base-first into amber glass protects the most volatile top
notes from sitting exposed longest, and a 0.01 g scale is specified
because several materials are dosed at 0.30-0.50 g, where a 0.1 g
scale error would be a 20-30% dosing error.  Resting the neat
concentrate 7 days lets the resins and absolutes marry before
dilution; 4-6 weeks of maceration after dilution is the window where
harsh alcohol edges and the leather accord typically round off.
Daily shaking in week 1, then weekly, balances homogenisation
against needless oxygen exposure.  Chilling and paper-filtering only
if cloudy avoids stripping material from a batch that is already
clear, and the final 48 h rest lets the filtered blend settle.

Safety reasoning
----------------
The entry carries flammability, eye / child / broken-skin warnings, a
24-48 h inner-elbow patch test, and an explicit instruction to check
each supplier's IFRA limit before wearing, because several materials
here (violet leaf, cypriol, leather accords) carry category limits
that vary by supplier and grade.  Nothing in the entry promises
regulatory compliance -- that check is deliberately left to the maker
with their actual materials in hand.
"""
import os

TOP = [("cardamom EO", 0.60), ("violet leaf absolute", 0.30)]
HEART = [("orris butter", 0.40), ("alpha-ionone", 1.20), ("Hedione", 1.50)]
BASE = [
    ("Polysantol", 3.60),
    ("Ebanol", 1.80),
    ("Australian sandalwood EO", 1.50),
    ("Ambroxan", 2.40),
    ("Iso E Super", 2.60),
    ("Virginian cedarwood EO", 1.20),
    ("cypriol EO (papyrus)", 0.50),
    ("Suederal LT leather accord", 0.40),
]
ALCOHOL_G = 82.00


def grams(items):
    return "; ".join(f"{name} {weight:.2f}g" for name, weight in items)


def build_entry():
    concentrate = sum(w for _, w in TOP + HEART + BASE)
    sandalwood = sum(w for name, w in BASE
                     if name in ("Polysantol", "Ebanol",
                                 "Australian sandalwood EO"))
    total = concentrate + ALCOHOL_G
    # Arithmetic audit: subtotals, dilution and the claimed batch size
    # must all agree exactly (to the centigram the scale can weigh).
    assert round(concentrate, 2) == 18.00, concentrate
    assert round(sandalwood, 2) == 6.90, sandalwood
    assert round(total, 2) == 100.00, total
    assert round(concentrate / total * 100) == 18
    assert round(sandalwood / concentrate * 100, 1) == 38.3
    lines = [
        "Santal-inspired (not Le Labo's formula): 100.00g finished, "
        "18% concentrate, 6-week maceration",
        f"Top: {grams(TOP)}.",
        f"Heart: {grams(HEART)}.",
        f"Base: {grams(BASE)}.",
        f"Concentrate {concentrate:.2f}g (sandalwood accord "
        f"{sandalwood:.2f}g = 38.3% of it); add perfumer's alcohol "
        f"{ALCOHOL_G:.2f}g = {total:.2f}g.",
        "Method: weigh base, heart, then top into amber glass on a "
        "0.01g scale; swirl, seal, rest concentrate 7 days dark. Add "
        "alcohol, shake 1 minute; macerate 4-6 weeks cool and dark, "
        "shaking daily in week 1, then weekly. If cloudy, chill 24h "
        "and paper-filter; bottle, rest 48h.",
        "Safety: flammable; keep from eyes, children and broken skin. "
        "Patch-test one spray inside the elbow, wait 24-48h, stop if "
        "red or itchy. Check each supplier's IFRA limit before wearing.",
    ]
    entry = "\n".join(lines)
    validate_entry(entry, concentrate, sandalwood, total)
    return entry


def validate_entry(entry, concentrate, sandalwood, total):
    """Cross-check the rendered text against the formula data.

    The entry is the deliverable, so validation runs on the final
    string itself: if a future edit rewords a line and accidentally
    drops a gram figure, a percentage, or a safety phrase, the build
    fails loudly instead of silently shipping a wrong recipe.
    """
    # Competition gate: 1-1000 characters, no trailing newline padding.
    assert 1 <= len(entry) <= 1000, len(entry)
    assert entry == entry.strip(), "entry must not have outer padding"
    assert "\n\n" not in entry, "no blank lines in the entry"

    # Structure: exactly the seven promised lines, in order.
    lines = entry.split("\n")
    assert len(lines) == 7, len(lines)
    assert lines[0].startswith("Santal-inspired"), lines[0]
    assert lines[1].startswith("Top: "), lines[1]
    assert lines[2].startswith("Heart: "), lines[2]
    assert lines[3].startswith("Base: "), lines[3]
    assert lines[4].startswith("Concentrate "), lines[4]
    assert lines[5].startswith("Method: "), lines[5]
    assert lines[6].startswith("Safety: "), lines[6]

    # Honesty guard: inspired-by framing must stay, and the text must
    # never claim to be the commercial formula it evokes.
    assert "not Le Labo's formula" in entry
    assert "Le Labo's formula:" not in entry.replace(
        "not Le Labo's formula", "")

    # Every ingredient and its exact gram figure appears verbatim,
    # so the printed recipe is weighable exactly as written.
    for name, weight in TOP + HEART + BASE:
        assert f"{name} {weight:.2f}g" in entry, (name, weight)

    # Subtotal and dilution figures appear verbatim and agree with
    # the tuples: 18.00 g concentrate, 6.90 g sandalwood accord,
    # 82.00 g alcohol, 100.00 g finished at 18%.
    for figure in (f"{concentrate:.2f}g", f"{sandalwood:.2f}g",
                   f"{ALCOHOL_G:.2f}g", f"{total:.2f}g"):
        assert figure in entry, figure
    assert "18% concentrate" in entry
    assert "38.3% of it" in entry
    assert round(concentrate / total * 100) == 18
    assert round(sandalwood / concentrate * 100, 1) == 38.3
    assert round(concentrate + ALCOHOL_G, 2) == round(total, 2)

    # Layer subtotals stay in the designed proportions: a light top,
    # a transparent heart, and a base-dominated dry-down.
    top_g = round(sum(w for _, w in TOP), 2)
    heart_g = round(sum(w for _, w in HEART), 2)
    base_g = round(sum(w for _, w in BASE), 2)
    assert (top_g, heart_g, base_g) == (0.90, 3.10, 14.00)
    assert top_g < heart_g < base_g
    assert round(top_g + heart_g + base_g, 2) == round(concentrate, 2)

    # Process essentials must survive any rewording: precise scale,
    # concentrate rest, maceration window, and the final rest.
    for phrase in ("0.01g scale", "rest concentrate 7 days",
                   "macerate 4-6 weeks", "6-week maceration",
                   "rest 48h"):
        assert phrase in entry, phrase

    # Safety essentials must survive any rewording: flammability,
    # vulnerable-site warnings, patch test with its wait window, and
    # the per-supplier IFRA check.
    for phrase in ("flammable", "keep from eyes, children and "
                   "broken skin", "Patch-test", "24-48h",
                   "stop if red or itchy", "IFRA limit"):
        assert phrase in entry, phrase


def main():
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()

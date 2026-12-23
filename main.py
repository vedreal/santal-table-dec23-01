"""Write the Santal 33-inspired beginner perfume recipe to /output/entry.txt."""

import os

ENTRY = """Santal at the Kitchen Table (inspired by Santal 33, not Le Labo's formula)
100g batch, weigh on a 0.1g scale:
Perfumer's alcohol 83g; sandalwood oil 6g; cedarwood oil 2.5g; ambroxan 10% solution 2g; iris fragrance oil 1.5g; leather fragrance oil 1.5g; cardamom oil 1.5g; violet fragrance oil 1g; papyrus (cypriol) oil 1g. Total: 100g.
Expect creamy sandalwood and cedar under a cardamom sparkle, powdery iris-violet, then dry leather, papyrus and warm ambrox.
Use only skin-safe, cosmetic-grade oils. In a clean glass bottle, add the oils heaviest first, swirl 30 seconds, then add the alcohol. Cap, shake 1 minute, label and date it.
Macerate 14 days in a cool, dark cupboard, shaking daily for the first week; curing 4 weeks makes it rounder. If cloudy, rest 2 days, then pour through a coffee filter into a spray bottle.
PATCH TEST FIRST: spray a little on your inner elbow, wait 24 hours, and do not use if it itches, burns or reddens. Keep away from eyes, broken skin and flames."""

# Self-checks: gate limit, the 100g batch arithmetic, and note coverage.
assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
assert sum([83, 6, 2.5, 2, 1.5, 1.5, 1.5, 1, 1]) == 100
for note in ("sandalwood", "cardamom", "iris", "violet", "ambrox",
             "leather", "papyrus", "cedar"):
    assert note in ENTRY.lower(), note


def main() -> None:
    # The grader reads /output/entry.txt; create the directory first.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

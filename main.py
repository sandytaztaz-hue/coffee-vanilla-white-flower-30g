"""Write a beginner DIY perfume recipe to /output/entry.txt."""

import os

ENTRY = """Beginner coffee-vanilla perfume inspired by Black Opium notes only.
Yield: 30.0 g, 15% concentrate, for one 30 ml atomizer.

Weigh in grams: perfumer's alcohol (190-proof ethanol) 25.5;
vanilla absolute 1.1; coffee CO2 extract 0.8; jasmine absolute 0.6;
orange blossom absolute 0.5; patchouli essential oil 0.4;
cedarwood essential oil 0.4; pear accord 0.4;
pink pepper essential oil 0.3.

Steps:
1. Use a 0.1 g scale and clean glass bottle. Warm thick absolutes
gently in warm water until pourable.
2. Add base first: vanilla, coffee, patchouli, cedarwood. Then heart:
jasmine, orange blossom. Then top: pear, pink pepper.
3. Add alcohol last, cap, shake 1 minute until mixed.
4. Macerate 14 days in a dark, cool place, shaking daily. Rest 2 days,
filter if cloudy, then fill the atomizer.
Safety: patch test on inner elbow, wait 24-48 hours, use only if no
irritation. Keep from flame, eyes, broken skin. Stop if redness or
itching occurs. Label name and date.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()

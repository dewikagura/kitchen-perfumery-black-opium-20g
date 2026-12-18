# Kitchen perfumery entry: writes the Black Opium-inspired recipe spec.
import os

ENTRY = """Black Opium-Inspired Kitchen Perfume — 20g Batch
Perfumer's alcohol 16.4g
Coffee absolute 1.2g · Vanilla absolute 1.0g
Jasmine absolute 0.5g · Orange blossom absolute 0.3g
Pear accord 0.2g · Pink pepper oil 0.1g
Patchouli oil 0.2g · Cedarwood oil 0.1g
Weigh on a 0.01g scale into a glass vial: patchouli and cedar, coffee and vanilla, jasmine and orange blossom, then pear and pink pepper last. Add alcohol, cap, shake 30 seconds, label with the date. The coffee-vanilla heart leads, white flowers lift it, pear and pink pepper add the opening sparkle, and patchouli-cedar gives the warm dry-down. Macerate sealed, dark and cool, 14 days, shaking daily week one; rest 3 days before wearing. Safety: patch-test one drop inside the elbow, wait 24 hours, and stop if redness or itching appears; keep away from eyes, flames, and broken skin.
"""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

import os

TEXT = """Black Opium-inspired perfume, beginner 30g batch (20% concentrate)
Built only from its public notes: coffee, vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, cedar.

Weigh (0.01g scale) into glass:
Coffee absolute 1.20g
Vanilla absolute 1.50g
Jasmine absolute 0.80g
Orange blossom absolute 0.60g
Pear accord 0.70g
Pink pepper essential oil 0.25g
Patchouli essential oil 0.60g
Cedarwood essential oil 0.35g
Subtotal 6.00g. Add perfumer's alcohol (96% ethanol) 24.00g. Total 30.00g.

Steps: add oils/absolutes first, swirl, add alcohol, cap, shake 1 minute. Macerate dark and cool 14 days, shake daily; then rest 3 more days untouched. Chill 24h, filter if cloudy, decant to spray.

Safety: patch-test a drop inside elbow, wait 24h; stop if red, itchy or burning. Check each supplier's IFRA/skin limit before use and lower any ingredient above it. Keep from eyes, flames and children; do not drink; not for broken skin.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if out_dir:
        candidates.append(os.path.join(out_dir, "entry.txt"))
    else:
        candidates.append("/output/entry.txt")
    candidates.append("entry.txt")
    data = TEXT.encode("utf-8")
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "wb") as f:
                f.write(data)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to any candidate path")


if __name__ == "__main__":
    main()

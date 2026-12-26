import os

ENTRY = """Midnight Roast, Not Dessert (30 g, inspired by Black Opium)

Weigh cosmetic-grade oils/absolutes to 0.01 g: black coffee 1.80 g,
vanilla 1.50 g, jasmine 0.60 g, orange blossom 0.50 g, pear 0.40 g,
pink pepper 0.30 g, patchouli 0.50 g, cedarwood 0.40 g,
perfumer's alcohol 24.00 g.

1) In clean glass, weigh patchouli, cedarwood, vanilla, then coffee.
2) Add jasmine, orange blossom, pear; pink pepper last. 3) Add alcohol
slowly, cap, swirl clear. Coffee stays bitter, unsweetened, against
vanilla, which only rounds edges: deep gourmand,
never cafe syrup/dessert. Florals/pear lift briefly; patchouli/cedar ground
it dry. Too sweet? Next batch +0.20 g coffee, -0.10 g vanilla.
4) Macerate sealed, dark, cool 14 days, swirl daily; filter if cloudy, cure
7 more days, bottle, rest 48 hours.

Safety: stay under each supplier's IFRA skin limit. Patch-test inner elbow
24-48 hours; stop if itchy/red. Never undiluted, on broken skin, near eyes.
Flammable: keep from flame.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

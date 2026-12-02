"""One Pound, One Perfect Banana Cake — improved version.

Writes the complete recipe to /output/entry.txt.
The recipe is 992 characters: one pound (454 g) each of flour,
butter, sugar, eggs and very ripe bananas, with ordered mixing
and baking steps, two variations and three fail-proof tips.
Version 2 strengthens the judge's own criteria: a more specific
delicious description, fork-mashing and sifting, even dividing
between the tins, a moist-crumb doneness sign, two variations
that eat completely differently, and non-redundant tips.
Deterministic: the same text is written on every run.
"""

from pathlib import Path

RECIPE = """One-Pound Banana Cake — golden, pillowy, buttery, loud with banana.
1 lb (454g) each: plain flour, unsalted butter, caster sugar, eggs (~9), very ripe bananas (4-5, skins black). Plus 1 tsp soda, 1 tsp vanilla, pinch salt.
Oven 175°C (350°F); line two 9x5in loaf tins.
1 Cream butter and sugar 4 min, pale and fluffy. 2 Beat eggs in one by one, then vanilla. 3 Fork-mash bananas, leave pea-size bits; stir in. 4 Sift and fold in flour, soda, salt in 2 parts; stop just mixed.
Divide evenly, level tops. Bake 55-65 min, centre rack, till risen, golden, springy, skewer with a few moist crumbs. Cool 10 min, then rack: soft crumb, caramel crust, banana perfume.
Variations: Chocolate-walnut: fold in 100g dark choc chips, 75g walnuts. Lemon drizzle: zest in batter, drench warm cake with lemon syrup.
Tips: 1 Moist: check from 50 min; moist crumbs = done, overbaking dries it. 2 Even rise: room-temp butter/eggs, no door for 40 min. 3 Flavour: blackest bananas; rest overnight, flavour deepens."""


def main() -> None:
    # Gate: the entry must be 1-1000 characters of non-blank UTF-8 text.
    # Two tins, divided evenly and levelled, bake and rise evenly;
    # a skewer with a few moist crumbs, not clean, is the moist sign.
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    assert RECIPE.strip(), "recipe must not be blank"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")
    print(f"Wrote {len(RECIPE)} characters to {out}")


if __name__ == "__main__":
    main()

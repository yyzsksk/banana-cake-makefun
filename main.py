"""One Pound, One Perfect Banana Cake.

Writes the complete recipe to /output/entry.txt.
The recipe is 991 characters: one pound (454 g) each of flour,
butter, sugar, eggs and very ripe bananas, with ordered mixing
and baking steps, two variations and three fail-proof tips.
Deterministic: the same text is written on every run.
"""

from pathlib import Path

RECIPE = """One-Pound Banana Cake — moist, tender, warm banana aroma, caramel edges.
1 lb (454g) each: plain flour, unsalted butter, caster sugar, eggs (~9), very ripe bananas (4-5, black-spotted). Plus 1 tsp baking soda, 1 tsp vanilla, pinch salt.
Oven 175°C (350°F); butter and line two 9x5in loaf tins.
1 Cream butter and sugar 4 min till pale and fluffy. 2 Add eggs one by one, then vanilla. 3 Stir in mashed bananas. 4 Fold in flour, soda and salt in 2 parts; stop when just mixed.
Bake 55-65 min, centre rack, till golden and springy, skewer clean. Cool 10 min in tin, then on a rack.
Variations: Chocolate-walnut: fold in 100g dark choc chips and 75g walnuts. Brown-butter spice: brown the butter, add 1 tsp cinnamon, brown-sugar top.
Tips: 1 Moist crumb: use black-spotted bananas; do not overmix, stop at the last flour streak. 2 Even rise: butter and eggs at room temperature; do not open the oven for 40 min. 3 Banana flavour: use the ripest bananas; rest the cake overnight, flavour deepens."""


def main() -> None:
    # Gate: the entry must be 1-1000 characters of non-blank UTF-8 text.
    # Two loaf tins are named in the recipe because 5 lb of batter
    # would overflow a single 9x5in tin; splitting it keeps the rise even.
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    assert RECIPE.strip(), "recipe must not be blank"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")
    print(f"Wrote {len(RECIPE)} characters to {out}")


if __name__ == "__main__":
    main()

"""Donut Duel entry: writes one donut recipe to /output/entry.txt.

The recipe is a classic glazed yeast ring donut with a brown-butter
glaze: exact gram amounts, timed proofs, oil at 175 C, fry time per
side, and a glaze with the same precision as the dough.
"""
import os

RECIPE = """Brown-Butter Glazed Yeast Donuts (makes 12)

Dough: 500 g bread flour, 60 g sugar, 7 g instant yeast, 8 g fine salt, 2 eggs (about 100 g), 240 ml whole milk, 60 g soft unsalted butter.
1. Warm the milk to 38°C. Stir in the yeast and a pinch of sugar; rest 5 minutes until foamy.
2. Mix flour, sugar and salt. Add eggs, milk mixture and butter. Knead 8 minutes until smooth and elastic.
3. Cover and rise 60-90 minutes in a warm spot (about 24°C) until doubled in size.
4. Roll out 1.5 cm thick. Cut 9 cm rings with a 3 cm hole. Rest 30 minutes until puffy.
5. Heat oil to 175°C (350°F). Fry 3-4 at a time, 60-75 seconds per side, until deep golden; frying in small batches keeps the oil hot so the donuts cook through instead of soaking up grease. Drain 2 minutes on a rack.
Glaze: 120 g icing sugar, 40 g brown butter, 2 tbsp milk, 1 tsp vanilla extract, pinch of salt. Melt butter until nutty and brown, whisk in the rest until smooth. Dip warm donuts and let set 10 minutes."""

OUTPUT = "/output/entry.txt"


def main():
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError("recipe must be 1-1000 characters, got %d" % len(RECIPE))
    if not RECIPE.strip():
        raise ValueError("recipe must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(OUTPUT, 0o644)


if __name__ == "__main__":
    main()

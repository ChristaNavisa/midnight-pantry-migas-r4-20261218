import os

CARD = """Garlic-Paprika Migas with a Fried Egg
10 minutes, 1 pan, serves 1. Stale bread, rescued.
You need: 120 g stale bread (2 thick slices), torn into 2 cm pieces; 3 tbsp olive oil; 3 garlic cloves, sliced; 1 tsp smoked paprika; 1/2 tsp salt; 60 ml water; 1 egg; 1 tsp vinegar.
1. Heat 2 tbsp oil in a wide pan on medium, 1 minute. Add garlic; cook 30 seconds, pale gold.
2. Add bread, salt and paprika. Toss until every piece is rust-red and glossy.
3. Sprinkle over the water, cover, cook 1 minute on medium-low: centres steam soft.
4. Uncover, medium-high, fry 3-4 minutes, turning twice, until edges crisp deep gold.
5. Push migas aside, add 1 tbsp oil, fry the egg 2 minutes: white set, yolk runny.
6. Plate warm, egg on top, vinegar over all. Eat at once, yolk first.
Pro tip: that covered minute is the rescue - dry bread alone fries into croutons, but steamed-then-crisped migas stay tender inside and soak up the yolk.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(CARD)

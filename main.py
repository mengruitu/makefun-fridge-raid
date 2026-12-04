from pathlib import Path

TEXT = """Cheesy Egg-Oat Veggie Skillet
10 minutes | 1 serving | About 28 g protein
Ingredients: 2 eggs, 1/2 cup quick oats, 1/2 cup frozen mixed vegetables, 1/3 cup plain Greek yogurt, 2 tablespoons grated cheese, 1 teaspoon oil, 1/2 cup water, and a pinch each of salt and pepper.
1. Heat the oil in a skillet over medium heat. Add the frozen vegetables and cook for 2 minutes.
2. Stir in oats, 1/2 cup water, salt, and pepper. Cook for 3 minutes until the oats soften.
3. Crack in the eggs and stir for about 2 minutes until fully set. Top with cheese and let it melt for 1 minute. Take off the heat and spoon the yogurt on top."""

# The bounty requires 1 to 1000 characters, counted before UTF-8 encoding.
if not 1 <= len(TEXT) <= 1000:
    raise SystemExit(1)

Path("/output/entry.txt").write_text(TEXT, encoding="utf-8")

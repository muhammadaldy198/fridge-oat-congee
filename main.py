import os

# One complete recipe, written to /output/entry.txt.

ENTRY = """Silky Egg-Drop Oat Congee with Peas & Toast Soldiers
Serves 1. Protein: ~34g. Time: 9 minutes, one pan.
Ingredients: 50g oats; 350ml water; 80g frozen peas; 2 eggs, beaten; 100g Greek yogurt; 1 slice bread; 1 tsp soy sauce; 1/2 tsp sesame oil; chilli flakes, salt, black pepper.
1. Toast the bread; cut into soldiers.
2. Simmer oats, water and a pinch of salt in a pan, stirring, 4 minutes, until porridge-thick.
3. Stir in peas; cook 1 minute. Season with soy, sesame oil and pepper.
4. Take off the heat. Pour in eggs in a thin stream, stirring slowly, so they set in silky ribbons, 1 minute.
5. Spoon into a bowl. Swirl yogurt on top, scatter chilli flakes, and dip the crisp soldiers into the soft, savoury oats."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

import os

LINES = [
    "Perfect Iced Matcha Latte in Grams",
    "4 g ceremonial matcha, 48 g water at 75C, 15 g honey or syrup, 180 g cold milk, 120 g ice.",
    "Sift matcha into a bowl, add water, whisk in a fast W for 20 seconds to glossy, clump-free foam; stir in honey while warm.",
    "Fill a glass with ice, add milk, then pour matcha slowly over a spoon so it layers green on white; stir once.",
    "Tip: 1:12:45 matcha:water:milk is the balanced ratio; never use boiling water or it turns bitter as the ice melts.",
]


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()

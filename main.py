"""The Perfect Iced Matcha Latte in Grams: one short recipe."""

import os

RECIPE = (
    "Whisk 4g ceremonial matcha with 40g water at 75C until glossy and "
    "lump-free. Fill a glass with ice, add 150g cold milk and 10g honey, "
    "then pour the matcha slowly over the back of a spoon so it layers. "
    "Stir once before drinking. Tip: sift the matcha first and keep the "
    "water at 75C - boiling water scorches it bitter, 75C keeps it sweet."
)


def deliver(text):
    folder = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


if __name__ == "__main__":
    assert 1 <= len(RECIPE) <= 500, len(RECIPE)
    print(deliver(RECIPE))
    print(RECIPE)

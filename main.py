#!/usr/bin/env python3
"""Smoky Garlic-Butter Fried Rice with a Crispy Rice Crust.

Entry for make.fun bounty
u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.

Writes one complete fried rice recipe (plain text, <= 1000 characters)
to /output/entry.txt. Deterministic, stdlib only, no network, no input.
"""

import os

RECIPE = (
    "SMOKY GARLIC-BUTTER FRIED RICE\n"
    "Rice: 3 cups cold day-old jasmine. Sauce - whisk: 1 tbsp light soy, "
    "1 tsp dark soy, 1 tbsp oyster sauce, 1 tbsp Shaoxing, 1 tsp sesame "
    "oil, 1/2 tsp sugar, 1/4 tsp white pepper. Protein: 100g lap cheong, "
    "sliced. Veg: 1 cup peas, carrot, corn. Egg: 2, beaten. Aromatics: "
    "3 garlic cloves, sliced; 3 spring onions.\n"
    "1. Wok screaming hot, 1 tbsp oil; fry sausage 2 min. Remove.\n"
    "2. Garlic 30 sec on medium-high till golden; save half.\n"
    "3. Egg in, scramble 45 sec. Remove.\n"
    "4. 2 tbsp butter till foaming; add rice, press flat. Sear untouched 2 min "
    "on high, then toss 2 min.\n"
    "5. Sauce round the wok's hot edge; toss 1 min.\n"
    "6. Veg, egg, sausage, spring onions in; toss 1 min on high. Rest 1 min. "
    "Top with garlic.\n"
    "VARIATIONS: 1) Kimchi + 1 tbsp gochujang, no sausage. "
    "2) Prawns + pineapple.\n"
    "TIPS: 1) Cold day-old rice; break clumps with wet hands. "
    "2) Max heat, sear undisturbed - that crust is wok hei. "
    "3) Sauce on hot metal, never on rice, so grains fry not steam.\n"
)

MAX_CHARS = 1000


def main() -> None:
    text = RECIPE
    if not (1 <= len(text) <= MAX_CHARS) or not text.strip():
        raise SystemExit(
            "recipe must be 1-%d non-blank characters, got %d"
            % (MAX_CHARS, len(text))
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()

"""Write the one-line pancake recipe entry to /output/entry.txt."""

import os

ENTRY = (
    "Whisk 200g flour+2tsp baking powder+½tsp salt+240ml milk+1 egg+2Tbsp "
    "melted butter; rest 10min, fry 60ml at 190C, flip when bubbles "
    "pop/edges set (~2min), 60s more—leave it lumpy, never smooth."
)


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
    except OSError:
        pass
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

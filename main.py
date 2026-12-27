# Perfect grilled cheese, one line (199 chars). Main-session re-check done.
import os

ENTRY = (
    "Thinly mayo both outsides of thick sourdough, pile grated sharp cheddar "
    "and Gruyère edge-to-edge over Dijon, griddle low 3-4 min/side, letting "
    "stray cheese fry into a lacy frico skirt, rest 1 minute."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

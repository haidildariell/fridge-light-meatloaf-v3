# Your Fridge Light Saw Everything at 3 A.M. — one-line entry.
SCENE = "3 a.m.: Dad's meatloaf, 'TUESDAY - DO NOT,' eaten anyway:"
EXCUSE = "'it was blocking the milk.'"
BLAME = "Breakfast blames the cat. She has no thumbs."
TURN = "I have 40 watts."

LINE = " ".join((SCENE, EXCUSE, BLAME, TURN))


def main():
    assert len(LINE) <= 160, len(LINE)
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()

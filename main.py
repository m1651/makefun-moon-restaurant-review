import os

ENTRY = (
    "Book the crater rim, skip the tasting menu: our waiter floated "
    "off with the wine, the regolith bisque needed salt and an "
    "atmosphere, but Earth rising over dessert almost earned the "
    "Moon its second star."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

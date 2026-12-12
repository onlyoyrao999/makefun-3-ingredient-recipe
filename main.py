import os

ENTRY = (
    "Skip boiling: crisp 500g gnocchi in 75g salted butter 3 min/side untouched; "
    "sizzle 12 sage leaves 20 sec as butter browns, toss—golden pillows, hazelnut sauce."
)


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

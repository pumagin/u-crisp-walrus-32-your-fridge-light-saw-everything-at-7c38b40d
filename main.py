import os

LINE = (
    "3 a.m.: Dad's 'evening out' Mom's labeled tiramisu with a soup spoon; "
    "at breakfast he'll blame Biscuit the dog, who fears dairy and sleeps through my shifts."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

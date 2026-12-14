import os

ENTRY = (
    "Jar-Light Night: at dusk, set your phone torch in a jam jar, "
    "eat by its glow, and invite the early dark to dinner."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

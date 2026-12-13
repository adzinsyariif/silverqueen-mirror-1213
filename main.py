import os

NOTE = "Morning, love. You're adored, you're late, and your shirt is inside out — in that order of importance."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()

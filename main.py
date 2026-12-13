"""The houseplant's long memory (make.fun bounty)."""
import os

LINE = (
    "I remember the August you forgot me for three weeks, "
    "the apology water, and the new fern — "
    "I forgave the drought, never the fern."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

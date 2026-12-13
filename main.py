# The fridge light keeps the night shift nobody applied for.
# It watches leftovers vanish and excuses get invented on the spot.
# This entry lets that tired witness finally file its report.
# One line only: the food, the mumbled excuse, the breakfast blame,
# and a last clause that shows why the blame will never stick.
import os

LINE = (
    "That's Mum's last pork adobo, eaten cold 'so the rice wouldn't "
    "feel abandoned'; at breakfast you'll blame Dad, who slept "
    "through three fire alarms."
)


def main() -> None:
    # The harness reads the judged text from /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

# Night shift, again. The bulb over the top shelf has seen
# every 3 a.m. raid this kitchen has ever produced, and it
# remembers exactly whose leftovers keep disappearing.
# Tonight the witness finally gets a sentence of its own:
# the dish, the excuse whispered with the door still open,
# and the poor sleeper who will take the blame at breakfast.
# The last clause is the bulb's revenge, because a man who
# slept through three fire alarms cannot be framed for lunch.
# Case closed before the kettle even boils.
import os

LINE = (
    "That's Mum's last pork adobo, eaten cold 'so the rice wouldn't "
    "feel abandoned'; at breakfast you'll blame Dad, who slept "
    "through three fire alarms."
)


def main() -> None:
    # Judged text lands in /output/entry.txt, one line only.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

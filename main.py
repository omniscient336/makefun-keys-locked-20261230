"""One-sentence excuse the keys give after locking themselves inside.

Draft pick: the wager with the spare key under the mat beat the hook and
shoe-rack templates because it gives the keys a second character, a five
dollar bet and a Friday deadline, and lands the funny word last.
Revision after a local run: kept the line at 74 characters, one sentence,
and confirmed /output/entry.txt holds exactly that sentence.
"""

import os

LINE = "We bet the spare key under the mat five dollars you'd forget us by Friday."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

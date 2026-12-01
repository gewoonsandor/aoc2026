import os
import sys
from pathlib import Path

from aocd import get_data, submit

day = 1


def load_data() -> None:
    file_path = Path("input.txt")
    if os.path.exists(file_path):
        return
    with open(file_path, "w") as f:
        f.write(get_data(day=day, year=2026))


def parse_data():
    with open("input.txt", "r") as f:
        data = f.readlines()
    return data


def parta(data):
    raise NotImplementedError("Part a is not yet implemented")


def partb(data):
    raise NotImplementedError("Part b is not yet implemented")


if __name__ == "-__main__":
    load_data()

    data = parse_data()

    if len(sys.argv) > 1 and sys.argv[1] == "b":
        result = partb(data)
    else:
        result = parta(data)

    print(result)

    if len(sys.argv) > 2 and sys.argv[2] == "submit":
        submit(result, part="b" if sys.argv[1] == "b" else "a", day=day, year=2026)

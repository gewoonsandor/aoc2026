import os
import sys
from pathlib import Path

from aocd import get_data, submit

day = 4


def load_data() -> None:
    file_path = Path("input.txt")
    if os.path.exists(file_path):
        return
    with open(file_path, "w") as f:
        f.write(get_data(day=day, year=2026))


def parse_data():
    with open("input.txt", "r") as f:
        data = [line.strip() for line in f.readlines()]
    return data


def get_min(code) -> int:
    for length in range(1, len(code)):
        colors = [None] * length
        for idx, color in enumerate(code):
            if color == "?":
                continue

            pos = idx % length

            if colors[pos] and colors[pos] != color:
                break

            colors[pos] = color
        else:
            return length
    return len(code)


def parta(data):
    return sum([get_min(code) for code in data])


def partb(data):
    return get_min("".join(data))


if __name__ == "__main__":
    load_data()

    data = parse_data()

    if len(sys.argv) > 1 and sys.argv[1] == "b":
        result = partb(data)
    else:
        result = parta(data)

    print(result)

    if len(sys.argv) > 2 and sys.argv[2] == "submit":
        submit(result, part="b" if sys.argv[1] == "b" else "a", day=day, year=2026)

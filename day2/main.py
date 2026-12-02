import os
import sys
from pathlib import Path

from aocd import get_data, submit

day = 2


def load_data() -> None:
    file_path = Path("input.txt")
    if os.path.exists(file_path):
        return
    with open(file_path, "w") as f:
        f.write(get_data(day=day, year=2026))


def parse_data():
    with open("input.txt", "r") as f:
        data = f.readline().strip()
    return data


def parta(data):
    mapping = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}

    tot_distance = 0
    curr_char = "r"
    for char in data:
        distance = mapping[char] - mapping[curr_char]
        if distance <= 0:
            distance = 6 + distance
        tot_distance += distance
        curr_char = char
    return tot_distance


def partb(data):
    return len(data) * 6 - len(list(set(data)))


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

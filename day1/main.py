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
        data = [int(x) for x in f.readlines()]
    return data


def parta(data):
    map = {}
    for item in data:
        if map.__contains__(item):
            map[item] += 1
        else:
            map[item] = 1

    sorted_keys = list(
        dict(sorted(map.items(), key=lambda item: item[1], reverse=True)).keys()
    )

    return int(sorted_keys[0]) * int(sorted_keys[1]) * int(sorted_keys[2])


def partb(data):
    map = {}
    for item in data:
        if map.__contains__(item):
            map[item] += 1
        else:
            map[item] = 1

    sorted_keys = list(
        dict(sorted(map.items(), key=lambda item: item[1], reverse=False)).keys()
    )

    return int(sorted_keys[0]) * int(sorted_keys[1]) * int(sorted_keys[2])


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

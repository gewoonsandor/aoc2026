import os
import sys
from pathlib import Path

from aocd import get_data, submit

day = 3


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


def parta(data):
    tot = 0
    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j] == "#":
                for k in range(j + 1, len(data[i])):
                    if data[i][k] == "#":
                        dist = k - j
                        if i + dist >= len(data):
                            continue
                        tot += (
                            1
                            if data[i + dist][j] == "#" and data[i + dist][k] == "#"
                            else 0
                        )
    return tot


def partb(data):
    tot = 0
    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j] == "#":
                for l in range(i + 1, len(data)):
                    for k in range(j + 1):
                        if data[l][k] == "#":
                            disty = l - i
                            distx = j - k
                            if l + distx >= len(data) or j + disty >= len(data[0]):
                                continue

                            if (
                                data[l + distx][k + disty] == "#"
                                and data[i + distx][j + disty] == "#"
                            ):
                                tot += 1
    return tot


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

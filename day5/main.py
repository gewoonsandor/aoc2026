import os
import sys
from itertools import chain, product
from pathlib import Path
from queue import Queue

from aocd import get_data, submit

day = 5


def load_data() -> None:
    file_path = Path("input.txt")
    if os.path.exists(file_path):
        return
    with open(file_path, "w") as f:
        f.write(get_data(day=day, year=2026))


def parse_data(path="input.txt"):
    with open(path, "r") as f:
        return f.readline().strip()[1:-1].split("] [")


def do_task(task, res):
    if task.isdigit():
        res = int(str(res) + task)
    elif task.startswith("*"):
        res *= int(task[1:])
    elif task.startswith("/"):
        res //= int(task[1:])
    elif "->" in task:
        a, b = task.split("->")
        res = int(str(res).replace(a, b))
    elif task == "oct":
        res = int(oct(res)[2:])
    else:
        res //= 10
    return res


def parta(data):
    seen: set[int] = {0}
    presses = chain.from_iterable(product(data, repeat=l) for l in range(1, 4))

    for seq in presses:
        res: int = 0
        for task in seq:
            res = do_task(task, res)
        seen.add(res)
    return sum(seen)


def partb(data):
    seen = {0}
    q = Queue()
    q.put(0)

    while not q.empty():
        n = q.get()

        for task in data:
            res = do_task(task, n)

            if res >= 10000 or res in seen:
                continue

            seen.add(res)
            q.put(res)

    return sum(list(seen))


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

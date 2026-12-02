print(
    "part a:",
    [
        r.append(
            (
                char,
                (r[-1][1] if r else 0)
                + (
                    {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}[char]
                    - {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}[
                        (r[-1][0] if r else "r")
                    ]
                    if {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}[char]
                    - {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}[
                        (r[-1][0] if r else "r")
                    ]
                    > 0
                    else 6
                    + {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}[char]
                    - {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}[
                        (r[-1][0] if r else "r")
                    ]
                ),
            )
        )
        or r[-1]
        for r in [[]]
        for char in open("input.txt").readline().strip()
    ][-1][1],
    "part b:",
    len(open("input.txt").readline().strip()) * 6
    - len(list(set(open("input.txt").readline().strip()))),
)

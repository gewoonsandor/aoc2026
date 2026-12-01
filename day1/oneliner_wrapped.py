print(
    "part a: "
    + str(
        sorted(
            [
                (num, [int(x) for x in open("input.txt").readlines()].count(num))
                for num in range(
                    max([int(x) for x in open("input.txt").readlines()]) + 1
                )
                if [int(x) for x in open("input.txt").readlines()].count(num) > 0
            ],
            key=lambda item: item[1],
            reverse=True,
        )[0][0]
        * sorted(
            [
                (num, [int(x) for x in open("input.txt").readlines()].count(num))
                for num in range(
                    max([int(x) for x in open("input.txt").readlines()]) + 1
                )
                if [int(x) for x in open("input.txt").readlines()].count(num) > 0
            ],
            key=lambda item: item[1],
            reverse=True,
        )[1][0]
        * sorted(
            [
                (num, [int(x) for x in open("input.txt").readlines()].count(num))
                for num in range(
                    max([int(x) for x in open("input.txt").readlines()]) + 1
                )
                if [int(x) for x in open("input.txt").readlines()].count(num) > 0
            ],
            key=lambda item: item[1],
            reverse=True,
        )[2][0]
    )
    + "\npart b: "
    + str(
        sorted(
            [
                (num, [int(x) for x in open("input.txt").readlines()].count(num))
                for num in range(
                    max([int(x) for x in open("input.txt").readlines()]) + 1
                )
                if [int(x) for x in open("input.txt").readlines()].count(num) > 0
            ],
            key=lambda item: item[1],
            reverse=False,
        )[0][0]
        * sorted(
            [
                (num, [int(x) for x in open("input.txt").readlines()].count(num))
                for num in range(
                    max([int(x) for x in open("input.txt").readlines()]) + 1
                )
                if [int(x) for x in open("input.txt").readlines()].count(num) > 0
            ],
            key=lambda item: item[1],
            reverse=False,
        )[1][0]
        * sorted(
            [
                (num, [int(x) for x in open("input.txt").readlines()].count(num))
                for num in range(
                    max([int(x) for x in open("input.txt").readlines()]) + 1
                )
                if [int(x) for x in open("input.txt").readlines()].count(num) > 0
            ],
            key=lambda item: item[1],
            reverse=False,
        )[2][0]
    )
)

from operator import add, sub
from pathlib import Path

from aoc_utils import *

INPUT_FILE = Path(__file__).parent / "input"


def parse_op(line):
    op = add if "+" in line else sub
    ints = parse_relints(line)
    if len(ints) == 1:
        return lambda x: op(ints[0], x)
    elif len(ints) == 2:
        if "<" in line:
            return lambda x: op(ints[0], x) if x < ints[1] else x
        if ">" in line:
            return lambda x: op(ints[0], x) if x > ints[1] else x
    raise ValueError("Invalid operation line")


def merge_intervals(intervals):
    from collections import Counter

    split_totals = Counter()
    for interval in intervals:
        if interval[0] > interval[1]:
            pass
        else:
            split_totals[interval[0]] += interval[2]
            split_totals[interval[1] + 1] -= interval[2]

    new_intervals = []
    current_total = 0
    sorted_keys = sorted(split_totals.keys())
    start = sorted_keys[0]
    for key in sorted_keys:
        if current_total != 0:
            new_intervals.append([start, key - 1, current_total])
        current_total += split_totals[key]
        start = key
    return new_intervals


def apply_intervals(intervals, line):
    els = line.split()
    if len(els) == 5:
        if "+" in els:
            ints = [int(els[-1])]
        else:
            ints = [int(els[2])]
    if len(els) == 9:
        if "+" in els:
            ints = [int(els[4]), int(els[-1])]
        else:
            ints = [int(els[2]), int(els[-1])]

    new_intervals = []
    for interval in intervals:
        if len(ints) == 1:
            if "+" in els:
                new_intervals.append(
                    [interval[0] + ints[0], interval[1] + ints[0], interval[2]]
                )
            else:
                # Reverse interval order because of negation
                new_intervals.append(
                    [ints[0] - interval[1], ints[0] - interval[0], interval[2]]
                )
        if len(ints) == 2:
            if "<" in els:
                if "+" in els:
                    # Apply addition for intervals where x < ints[1]
                    new_intervals.append(
                        [
                            interval[0] + ints[0],
                            min(interval[1], ints[1] - 1) + ints[0],
                            interval[2],
                        ]
                    )
                    # Stay constant for intervals where x >= ints[1]
                    new_intervals.append(
                        [
                            max(interval[0], ints[1]),
                            interval[1],
                            interval[2],
                        ]
                    )
                if "-" in els:
                    # Apply subtraction for intervals where x < ints[1]
                    new_intervals.append(
                        [
                            ints[0] - min(interval[1], ints[1] - 1),
                            ints[0] - interval[0],
                            interval[2],
                        ]
                    )
                    # Stay constant for intervals where x >= ints[1]
                    new_intervals.append(
                        [
                            max(interval[0], ints[1]),
                            interval[1],
                            interval[2],
                        ]
                    )

            if ">" in els:
                if "+" in els:
                    # Stay constant for intervals where x <= ints[1]
                    new_intervals.append(
                        [
                            interval[0],
                            min(interval[1], ints[1]),
                            interval[2],
                        ]
                    )
                    # Apply addition for intervals where x > ints[1]
                    new_intervals.append(
                        [
                            max(interval[0], ints[1] + 1) + ints[0],
                            interval[1] + ints[0],
                            interval[2],
                        ]
                    )
                if "-" in els:
                    # Stay constant for intervals where x <= ints[1]
                    new_intervals.append(
                        [
                            interval[0],
                            min(interval[1], ints[1]),
                            interval[2],
                        ]
                    )
                    # Apply subtraction for intervals where x > ints[1]
                    print(ints, interval)
                    new_intervals.append(
                        [
                            ints[0] - interval[1],
                            ints[0] - max(interval[0], ints[1] + 1),
                            interval[2],
                        ]
                    )
    return new_intervals


class Solution:
    def __init__(self):
        self.input = read_input(INPUT_FILE)

    def apply_algo(self, acc):
        for line in self.input:
            acc = parse_op(line)(acc)
        return acc

    def solve_part_1(self):
        acc = 2026

        answer = self.apply_algo(acc)
        print(answer)
        return answer

    def solve_part_2(self):
        intervals = [[-np.inf, np.inf, 1]]

        for i, line in enumerate(self.input):
            new_intervals = apply_intervals(intervals, line)
            intervals = merge_intervals(new_intervals)

        answer = 0
        for interval in intervals:
            answer += interval[2] if interval[0] <= 2026 <= interval[1] else 0

        # acc = {2026}
        # for line in tqdm(self.input[::-1]):
        #     print(len(acc))
        #     op = add if "+" in line else sub
        #     ints = parse_relints(line)
        #     if len(ints) == 1:
        #         if op == add:
        #             acc = {a - ints[0] for a in acc}
        #         else:
        #             acc = {ints[0] - a for a in acc}
        #     if len(ints) == 2:
        #         all_pos = set()
        #         for a in acc:
        #             if op == add:
        #                 pos = a - ints[0]

        #             if op == sub:
        #                 pos = ints[0] - a

        #             if "<" in line and pos < ints[1]:
        #                 all_pos.add(pos)
        #             if "<" in line and a >= ints[1]:
        #                 all_pos.add(a)
        #             if ">" in line and pos > ints[1]:
        #                 all_pos.add(pos)
        #             if ">" in line and a <= ints[1]:
        #                 all_pos.add(a)
        #         acc = all_pos
        # print(acc)
        # answer = len(acc)
        # r_start = 300
        # r_end = r_start + 300
        # x_range = range(r_start, r_end)
        # vals = [self.apply_algo(i) for i in x_range]
        # print(vals)
        # import matplotlib.pyplot as plt

        # plt.plot(x_range, vals)
        # plt.show()

        print(answer)
        return answer

    def save_results(self):
        with open(Path(__file__).parent / "part1", "w") as opened_file:
            opened_file.write(str(self.solve_part_1()))

        with open(Path(__file__).parent / "part2", "w") as opened_file:
            opened_file.write(str(self.solve_part_2()))


if __name__ == "__main__":
    solution = Solution()
    solution.save_results()

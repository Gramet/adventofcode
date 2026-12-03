from collections import Counter
from pathlib import Path

from aoc_utils import *

INPUT_FILE = Path(__file__).parent / "input"


class Solution:
    def __init__(self):
        self.input = read_ints(INPUT_FILE)

    def solve_part_1(self):
        count = Counter(self.input)
        answer = multiply_list([id for id, _ in count.most_common(3)])
        print(answer)
        return answer

    def solve_part_2(self):
        count = Counter(self.input)
        answer = multiply_list([id for id, _ in count.most_common()[:-4:-1]])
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

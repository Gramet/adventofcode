from collections import Counter
from itertools import cycle
from pathlib import Path

from aoc_utils import *

INPUT_FILE = Path(__file__).parent / "input"


class Solution:
    def __init__(self):
        self.input = read_input(INPUT_FILE)
        self.pattern = "roygbv"

    def solve_part_1(self):
        cur_pos = 0
        fields = cycle(self.pattern)
        next(fields)  # Initialize the cycle to the first field
        for char in self.input[0].strip():
            dist = 1
            next_pos = next(fields)
            print(next_pos, char, dist)
            while next_pos != char:
                dist += 1
                next_pos = next(fields)
                print(next_pos, char, dist)
            cur_pos += dist

        answer = cur_pos
        print(answer)
        return answer

    def solve_part_2(self):
        dist = 0

        counter = Counter(self.input[0].strip())
        print(counter)
        dist_map = {
            start_color: {
                end_color: (
                    (self.pattern.index(end_color) - self.pattern.index(start_color))
                    % len(self.pattern)
                )
                or 6
                for end_color in self.pattern
            }
            for start_color in self.pattern
        }
        cur_char = "r"
        for char in "rvbgyo":
            for _ in range(counter[char]):
                print(cur_char, char, dist)
                dist += dist_map[cur_char][char]
                cur_char = char
        print(dist_map)
        answer = dist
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

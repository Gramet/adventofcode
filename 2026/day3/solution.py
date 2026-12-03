from pathlib import Path

from aoc_utils import *

INPUT_FILE = Path(__file__).parent / "input"


class Solution:
    def __init__(self):
        self.input = read_input(INPUT_FILE)
        self.map = ascii_image_to_map(self.input)
        print(self.map)

    def solve_part_1(self):
        squares = 0
        max_dist = max(max(x, y) for x, y in self.map)
        for point in self.map:
            if self.map[point] == 1:
                for dist in range(1, min(max_dist - point.x, max_dist - point.y) + 1):
                    if (
                        self.map.get((point.x + dist, point.y + dist)) == 1
                        and self.map.get((point.x + dist, point.y)) == 1
                        and self.map.get((point.x, point.y + dist)) == 1
                    ):
                        squares += 1
        answer = squares
        print(answer)
        return answer

    def solve_part_2(self):
        squares = 0
        max_dist = max(max(x, y) for x, y in self.map)
        for point in self.map:
            if self.map[point] == 1:
                for dist in range(1, min(max_dist - point.x, max_dist - point.y) + 1):
                    if (
                        self.map.get((point.x + dist, point.y)) == 1
                        and self.map.get((point.x, point.y + dist)) == 1
                        and self.map.get((point.x + dist, point.y + dist)) == 1
                    ):
                        # print(f"Found square at {point} with dist {dist}")
                        squares += 1
                    for rot in range(1, max_dist * dist + 1):
                        if (
                            self.map.get((point.x + dist, point.y - rot)) == 1
                            and self.map.get((point.x + rot, point.y + dist)) == 1
                            and self.map.get(
                                (point.x + dist + rot, point.y + dist - rot)
                            )
                            == 1
                        ):
                            #     print(
                            #         f"Found rotated square at {point} with dist {dist} and rot {rot}"
                            #     )
                            #     print(
                            #         f"Rotated square summits: {(point.x, point.y)}, {(point.x + dist, point.y - rot)}, {(point.x + rot, point.y + dist)}, {(point.x + dist + rot, point.y + dist - rot)}"
                            #     )
                            squares += 1
        answer = squares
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

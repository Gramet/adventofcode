from pathlib import Path

from aoc_utils import *

INPUT_FILE = Path(__file__).parent / "input"


def add_digit(display: int, digit: int) -> int:
    if display == 0:
        return digit
    return display * 10 + digit


def mul_digit(display: int, digit: int) -> int:
    return display * digit


def oct_(display: int) -> int:
    return int(oct(display)[2:])


def bksp(display: int) -> int:
    return display // 10


def div_digit(display: int, digit: int) -> int:
    return display // digit


def shift(display: int, n1: int, n2: int) -> int:
    display_str = str(display)
    return int(display_str.replace(str(n1), str(n2)))


def parse_ops(button: str):
    button_str = button[1:-1]
    if button_str.isdigit():
        return lambda display: add_digit(display, int(button_str))
    if button_str == "bksp":
        return lambda display: bksp(display)
    if button_str.startswith("*"):
        n = int(button_str[1:])
        return lambda display: mul_digit(display, n)
    if button_str.startswith("/"):
        n = int(button_str[1:])
        return lambda display: div_digit(display, n)
    if button_str.startswith("oct"):
        return lambda display: oct_(display)
    if "->" in button_str:
        n1, n2 = map(int, button_str.split("->"))
        return lambda display: shift(display, n1, n2)
    raise ValueError(f"Unknown button: {button_str}")


def safe_op(op, display):
    res = op(display)
    if res >= 10000:
        return display
    else:
        return res


class Solution:
    def __init__(self):
        self.input = read_input(INPUT_FILE)
        self.buttons = self.input[0].strip().split(" ")
        self.ops = [parse_ops(button) for button in self.buttons]

    def solve_part_1(self):
        reachable = {0}
        for presses in range(3):
            new_reachable = set()
            for display in reachable:
                for op in self.ops:
                    new_reachable.add(op(display))
            reachable = new_reachable
        answer = sum(new_reachable)
        print(answer)
        return answer

    def solve_part_2(self):

        reachable = {0}
        checked = set()
        while True:
            new_reachable = set()
            for display in reachable:
                if display not in checked:
                    checked.add(display)
                    for op in self.ops:
                        result = safe_op(op, display)
                        new_reachable.add(result)
            if not new_reachable:
                break
            reachable = new_reachable
        answer = sum(checked)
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

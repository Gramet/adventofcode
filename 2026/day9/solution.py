from pathlib import Path

from aoc_utils import *

INPUT_FILE = Path(__file__).parent / "input"

EMPTY = 9
OBSTRUCTED = 0
VERTICAL = 1
HORIZONTAL = 2
F_SHAPE = 3
SEVEN_SHAPE = 4
L_SHAPE = 5
J_SHAPE = 6
CHR_MAP = {
    ".": EMPTY,
    "#": OBSTRUCTED,
    "|": VERTICAL,
    "-": HORIZONTAL,
    "F": F_SHAPE,
    "7": SEVEN_SHAPE,
    "L": L_SHAPE,
    "J": J_SHAPE,
}
inverted_chr_map = {v: k for k, v in CHR_MAP.items()}
CHR_COST_MAP = {
    OBSTRUCTED: 0,
    EMPTY: 0,
    VERTICAL: 2,
    HORIZONTAL: 3,
    F_SHAPE: 5,
    SEVEN_SHAPE: 7,
    L_SHAPE: 11,
    J_SHAPE: 13,
}

OBSTRUCTED_UP = [OBSTRUCTED, L_SHAPE, J_SHAPE, HORIZONTAL]
OBSTRUCTED_RIGHT = [OBSTRUCTED, L_SHAPE, F_SHAPE, VERTICAL]
OBSTRUCTED_LEFT = [OBSTRUCTED, SEVEN_SHAPE, J_SHAPE, VERTICAL]
OBSTRUCTED_DOWN = [OBSTRUCTED, SEVEN_SHAPE, F_SHAPE, HORIZONTAL]

WIRED_UP = [VERTICAL, F_SHAPE, SEVEN_SHAPE]
WIRED_LEFT = [HORIZONTAL, F_SHAPE, L_SHAPE]
WIRED_RIGHT = [HORIZONTAL, SEVEN_SHAPE, J_SHAPE]
WIRED_DOWN = [VERTICAL, L_SHAPE, J_SHAPE]

LEFT = (0, -1)
RIGHT = (0, 1)
DOWN = (1, 0)
UP = (-1, 0)


def deduce_point(neighbours: dict[tuple[int, int], int]):
    # Point in corner
    if neighbours[RIGHT] in OBSTRUCTED_RIGHT and neighbours[DOWN] in OBSTRUCTED_DOWN:
        return J_SHAPE
    if neighbours[RIGHT] in OBSTRUCTED_RIGHT and neighbours[UP] in OBSTRUCTED_UP:
        return SEVEN_SHAPE
    if neighbours[LEFT] in OBSTRUCTED_LEFT and neighbours[DOWN] in OBSTRUCTED_DOWN:
        return L_SHAPE
    if neighbours[LEFT] in OBSTRUCTED_LEFT and neighbours[UP] in OBSTRUCTED_UP:
        return F_SHAPE

    # Point between two #
    if neighbours[LEFT] in OBSTRUCTED_LEFT and neighbours[RIGHT] in OBSTRUCTED_RIGHT:
        return VERTICAL
    if neighbours[UP] in OBSTRUCTED_UP and neighbours[DOWN] in OBSTRUCTED_DOWN:
        return HORIZONTAL

    # in-going wires from side
    if neighbours[RIGHT] in WIRED_RIGHT and neighbours[LEFT] in WIRED_LEFT:
        return HORIZONTAL
    # in going wires from top/bot
    if neighbours[UP] in WIRED_UP and neighbours[DOWN] in WIRED_DOWN:
        return VERTICAL

    # Forced wired 7:
    if neighbours[LEFT] in WIRED_LEFT and neighbours[DOWN] in WIRED_DOWN:
        return SEVEN_SHAPE

    # Forced wired J:
    if neighbours[LEFT] in WIRED_LEFT and neighbours[UP] in WIRED_UP:
        return J_SHAPE

    # Forced wired F:
    if neighbours[RIGHT] in WIRED_RIGHT and neighbours[DOWN] in WIRED_DOWN:
        return F_SHAPE

    # Forced wired L:
    if neighbours[RIGHT] in WIRED_RIGHT and neighbours[UP] in WIRED_UP:
        return L_SHAPE

    return None


def get_possible_wires(neighbours) -> set[int]:
    possible_wires = {
        VERTICAL,
        HORIZONTAL,
        F_SHAPE,
        SEVEN_SHAPE,
        L_SHAPE,
        J_SHAPE,
    }
    if neighbours[UP] in OBSTRUCTED_UP:
        possible_wires.discard(VERTICAL)
        possible_wires.discard(L_SHAPE)
        possible_wires.discard(J_SHAPE)
    if neighbours[LEFT] in OBSTRUCTED_LEFT:
        possible_wires.discard(HORIZONTAL)
        possible_wires.discard(J_SHAPE)
        possible_wires.discard(SEVEN_SHAPE)
    if neighbours[RIGHT] in OBSTRUCTED_RIGHT:
        possible_wires.discard(HORIZONTAL)
        possible_wires.discard(F_SHAPE)
        possible_wires.discard(L_SHAPE)
    if neighbours[DOWN] in OBSTRUCTED_DOWN:
        possible_wires.discard(VERTICAL)
        possible_wires.discard(F_SHAPE)
        possible_wires.discard(SEVEN_SHAPE)

    if neighbours[UP] in WIRED_UP:
        possible_wires.discard(HORIZONTAL)
        possible_wires.discard(F_SHAPE)
        possible_wires.discard(SEVEN_SHAPE)
    if neighbours[LEFT] in WIRED_LEFT:
        possible_wires.discard(VERTICAL)
        possible_wires.discard(L_SHAPE)
        possible_wires.discard(F_SHAPE)
    if neighbours[RIGHT] in WIRED_RIGHT:
        possible_wires.discard(VERTICAL)
        possible_wires.discard(J_SHAPE)
        possible_wires.discard(SEVEN_SHAPE)
    if neighbours[DOWN] in WIRED_DOWN:
        possible_wires.discard(HORIZONTAL)
        possible_wires.discard(L_SHAPE)
        possible_wires.discard(J_SHAPE)

    return possible_wires


def get_wire_connections(wire):
    if wire == VERTICAL:
        return {UP, DOWN}
    if wire == HORIZONTAL:
        return {LEFT, RIGHT}
    if wire == F_SHAPE:
        return {RIGHT, DOWN}
    if wire == SEVEN_SHAPE:
        return {LEFT, DOWN}
    if wire == L_SHAPE:
        return {RIGHT, UP}
    if wire == J_SHAPE:
        return {LEFT, UP}
    return set()


def is_loop_closed(board, start_pos):
    visited = set()
    to_check = [start_pos]
    while to_check:
        current = to_check.pop()
        wire = board[current]
        connections = get_wire_connections(wire)
        for dir in connections:
            neigh = current + dir
            if board.get(neigh, OBSTRUCTED) == EMPTY:
                return False
            if neigh not in visited:
                visited.add(neigh)
                to_check.append(neigh)
    return True


class Solution:
    def __init__(self):
        self.input = read_input(INPUT_FILE)
        self.board = ascii_image_to_map(self.input, chr_map=CHR_MAP)

    def compute_board_price(self):
        cost = 0
        for point, wire in self.board.items():
            cost += CHR_COST_MAP[wire] * (1 + point.x + 1000 * point.y)
        return cost

    def solve_part_1(self):
        new = True
        while new:
            new = False
            for point, wire in self.board.items():
                if wire != EMPTY:
                    continue
                neighbours = {}
                for dir in deltas8_2d:
                    neigh = point + dir
                    neighbours[dir] = self.board.get(neigh, OBSTRUCTED)
                # print(neighbours)
                if deduced := deduce_point(neighbours):
                    print(f"Deduced {inverted_chr_map[deduced]} at {point}")
                    self.board[point] = deduced
                    new = True
            print_2d_image(self.board, inverted_chr_map)

        print_2d_image(self.board, inverted_chr_map)

        answer = self.compute_board_price()
        print(answer)
        return answer

    # def find_empty_loops(self):
    #     loops = []
    #     for point, wire in self.board.items():
    #         print(point, wire)
    #         if wire != EMPTY:
    #             continue
    #         if any(point in l for l in loops):
    #             # Already in a loop
    #             continue
    #         to_check = [x for x in point.neighbours(deltas4_2d)]
    #         loop = [point]
    #         while to_check:
    #             print(to_check)
    #             next_point = to_check.pop()
    #             if (
    #                 self.board.get(next_point, OBSTRUCTED) == EMPTY
    #                 and next_point not in loop
    #             ):
    #                 loop.append(next_point)
    #                 for n in next_point.neighbours(deltas4_2d):
    #                     to_check.append(n)

    #         loops.append(loop)
    #     return loops

    def solve_part_2(self) -> int | None:
        to_check = [(dict(self.board), 0)]
        empties = [p for p, w in self.board.items() if w == EMPTY]
        last = len(empties) - 1
        while to_check:
            # print(f"Boards to check: {len(to_check)}")
            current, idx = to_check.pop()
            # print("Current board:")
            # print_2d_image(current, inverted_chr_map)
            next_empty = empties[idx] if idx < len(empties) else None
            if next_empty is None:
                # print("No more empty points.")
                # print_2d_image(current, inverted_chr_map)
                continue
            # print(f"Next empty point: {next_empty}")
            possible = get_possible_wires(
                {dir: current.get(next_empty + dir, OBSTRUCTED) for dir in deltas4_2d}
            )
            if not possible:
                # print(f"No possible wires for {next_empty}")
                continue
            # print(
            #     f"Next empty: {next_empty}, possible wires: {[inverted_chr_map[w] for w in possible]}"
            # )
            for wire in possible:
                current[next_empty] = wire
                if is_loop_closed(current, next_empty):
                    if idx != last:
                        # print(
                        #     f"Loop closed at {next_empty} with remaining empty points."
                        # )
                        # print_2d_image(current, inverted_chr_map)
                        continue
                    else:
                        # print(
                        #     f"Loop closed at {next_empty} with no remaining empty points."
                        # )
                        print_2d_image(current, inverted_chr_map)

                        self.board = current
                        answer = self.compute_board_price()
                        print(answer)
                        return answer

                to_check.append((dict(current), idx + 1))

    def save_results(self):
        with open(Path(__file__).parent / "part1", "w") as opened_file:
            opened_file.write(str(self.solve_part_1()))

        with open(Path(__file__).parent / "part2", "w") as opened_file:
            opened_file.write(str(self.solve_part_2()))


if __name__ == "__main__":
    solution = Solution()
    solution.save_results()

from heapq import heapify
from pathlib import Path

from aoc_utils import *

INPUT_FILE = Path(__file__).parent / "input"

EMPTY = 0
WALL = 1
ROBOT = 2
SAFE = 3
DONE = 4
CHR_MAP = AOC_CHR_MAP | {"@": ROBOT, "S": SAFE, "D": DONE}


def find_positions(region_map, target):
    return tuple(pos for pos, val in region_map.items() if val == target)


def early_exit(state, visited, current_best, **kwargs):
    return state[0] >= current_best or (
        state[2] in visited and visited[state[2]] <= state[0]
    )


def early_exit_part2(state, visited, current_best, **kwargs):
    return (
        current_best < 1e100
        or state[1] >= current_best
        or (state[3] in visited and visited[state[3]] <= state[1])
    )


def get_next_states_for_robot(state, robot_pos, visited, region_map):
    next_states = []
    for dir in deltas4_2d:
        new_pos = robot_pos + dir
        if region_map.get(new_pos) in (EMPTY, SAFE):
            new_state = (
                state[0] + 1,
                state[1],
                tuple(new_pos if pos == robot_pos else pos for pos in state[2]),
            )
            next_states.append(new_state)
    return next_states


def get_next_states_for_robot_p2(state, visited, region_map):
    next_states = []
    for dir in deltas4_2d:
        all_robot_pos = []
        for robot_pos in state[3]:
            new_pos = robot_pos + dir
            if region_map.get(new_pos) in (EMPTY, SAFE, ROBOT):
                all_robot_pos.append(new_pos)
            else:
                all_robot_pos.append(robot_pos)

        next_states.append(
            (
                max(
                    man.manhattan_distance(pos)
                    for pos, man in zip(state[2], all_robot_pos)
                )
                + state[1]
                + 1,
                state[1] + 1,
                state[2],
                tuple(all_robot_pos),
            )
        )
    return next_states


def get_next_states(state, visited, region_map):
    for robot_pos in state[2]:
        if robot_pos in state[1]:
            continue
        next_states = get_next_states_for_robot(state, robot_pos, visited, region_map)
        for next_state in next_states:
            if not early_exit(next_state, visited, float("inf")):
                yield next_state
        break


def get_next_states_part2(state, visited, region_map):
    next_states = get_next_states_for_robot_p2(state, visited, region_map)
    # import time

    # time.sleep(1)
    for next_state in next_states:
        if not early_exit_part2(next_state, visited, float("inf")):
            yield next_state


def reach_target(state, **kwargs):
    return all(safe == robot for safe, robot in zip(state[1], state[2]))


def reach_target_part2(state, **kwargs):
    return all(safe == robot for safe, robot in zip(state[2], state[3]))


def update_visited(visited, state):
    visited[state[2]] = state[0]


def update_visited_part2(visited, state):
    visited[state[3]] = state[1]


def update_current_best(current_best, state, **kwargs):
    return min(current_best, state[0])


def update_current_best_part2(current_best, state, **kwargs):
    return min(current_best, state[1])


def compute_region_score(region, part):
    region = region.split("\n")
    region_map = ascii_image_to_map(region, CHR_MAP)
    max_start_dist = max(
        robot.manhattan_distance(pos)
        for pos, robot in zip(
            find_positions(region_map, SAFE), find_positions(region_map, ROBOT)
        )
    )

    start_pos = [
        (
            0,
            find_positions(region_map, SAFE),
            find_positions(region_map, ROBOT),
        )
    ]
    if part == 2:
        max_start_dist = max(
            robot.manhattan_distance(pos)
            for pos, robot in zip(
                find_positions(region_map, SAFE), find_positions(region_map, ROBOT)
            )
        )

        start_pos = [
            (
                max_start_dist,
                0,
                find_positions(region_map, SAFE),
                find_positions(region_map, ROBOT),
            )
        ]

    heapify(start_pos)

    score = shortest_path_heap(
        start_pos,
        visited={},
        early_exit=early_exit if part == 1 else early_exit_part2,
        get_next_states=get_next_states if part == 1 else get_next_states_part2,
        reach_target=reach_target if part == 1 else reach_target_part2,
        update_visited=update_visited if part == 1 else update_visited_part2,
        update_current_best=update_current_best
        if part == 1
        else update_current_best_part2,
        region_map=region_map,
    )

    return score


class Solution:
    def __init__(self):
        self.input = read_input_parts(INPUT_FILE)

    def solve_part_1(self):
        scores = []
        for region in self.input:
            score = compute_region_score(region, 1)
            scores.append(score)

        answer = multiply_list(scores)
        print(answer)
        return answer

    def solve_part_2(self):
        scores = []
        for region in self.input:
            score = compute_region_score(region, 2)
            print("Score for this region:", score)
            scores.append(score)

        answer = multiply_list(scores)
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

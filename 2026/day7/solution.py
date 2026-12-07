from pathlib import Path

from sympy import Symbol, linsolve

from aoc_utils import *

INPUT_FILE = Path(__file__).parent / "input"
from itertools import chain


class Solution:
    def __init__(self):
        self.input = read_input(INPUT_FILE)

    def solve_part_1(self):
        self.coordinates = {}
        self.between = []
        self.from_ = []
        for line in self.input:
            obj = line.split()[0]
            if "at" in line:
                coords = tuple(map(int, line.split("at")[1].split(",")))
                self.coordinates[obj] = coords
            elif "between" in line:
                parts = line.split("between")[1].split("and")
                obj1 = parts[0].strip()
                obj2 = parts[1].strip()
                self.between.append((obj, obj1, obj2))
            elif "from" in line:
                coos = line.split("is")[1].split("from")[0]
                dist = tuple(map(int, coos.split(",")))
                obj2 = line.split("from")[1].strip()
                self.from_.append((obj, dist, obj2))
            else:
                raise ValueError(f"Unrecognized line format: {line}")

        while True:
            self.from_ = list(set(self.from_))
            self.between = list(set(self.between))
            to_remove = []
            new = []
            for i, (obj, dist, obj2) in enumerate(self.from_):
                if obj2 in self.coordinates:
                    self.coordinates[obj] = (
                        self.coordinates[obj2][0] + dist[0],
                        self.coordinates[obj2][1] + dist[1],
                    )
                    to_remove.append(i)
                    new.append(obj)
            for i in reversed(to_remove):
                del self.from_[i]

            to_remove = []
            for i, (obj1, dist, obj2) in enumerate(self.from_):
                if obj1 in self.coordinates:
                    self.coordinates[obj2] = (
                        self.coordinates[obj1][0] - dist[0],
                        self.coordinates[obj1][1] - dist[1],
                    )
                    to_remove.append(i)
                    new.append(obj2)
            for i in reversed(to_remove):
                del self.from_[i]

            to_remove = []

            for i, (obj, obj1, obj2) in enumerate(self.between):
                if obj1 in self.coordinates and obj2 in self.coordinates:
                    to_remove.append(i)
                    self.coordinates[obj] = (
                        (self.coordinates[obj1][0] + self.coordinates[obj2][0]) // 2,
                        (self.coordinates[obj1][1] + self.coordinates[obj2][1]) // 2,
                    )
                    new.append(obj)
            for i in reversed(to_remove):
                del self.between[i]

            if not new:
                break

        answer = ",".join(map(str, self.coordinates["SHOVEL"]))
        print(answer)
        return answer

    def solve_part_2(self):

        all_objs = set()
        for line in self.input:
            obj = line.split()[0]
            if "at" in line:
                coords = tuple(map(int, line.split("at")[1].split(",")))
                all_objs.add(obj)
            elif "between" in line:
                parts = line.split("between")[1].split("and")
                obj1 = parts[0].strip()
                obj2 = parts[1].strip()
                all_objs.add(obj)
                all_objs.add(obj1)
                all_objs.add(obj2)
            elif "from" in line:
                coos = line.split("is")[1].split("from")[0]
                dist = tuple(map(int, coos.split(",")))
                obj2 = line.split("from")[1].strip()
                all_objs.add(obj)
                all_objs.add(obj2)
            else:
                raise ValueError(f"Unrecognized line format: {line}")

        symbols = {obj: (Symbol(f"{obj}_x"), Symbol(f"{obj}_y")) for obj in all_objs}
        eqs = []
        for line in self.input:
            obj = line.split()[0]
            if "at" in line:
                coords = tuple(map(int, line.split("at")[1].split(",")))
                eqs.append(symbols[obj][0] - coords[0])
                eqs.append(symbols[obj][1] - coords[1])
            elif "between" in line:
                parts = line.split("between")[1].split("and")
                obj1 = parts[0].strip()
                obj2 = parts[1].strip()
                eqs.append(symbols[obj][0] - (symbols[obj1][0] + symbols[obj2][0]) / 2)
                eqs.append(symbols[obj][1] - (symbols[obj1][1] + symbols[obj2][1]) / 2)
            elif "from" in line:
                coos = line.split("is")[1].split("from")[0]
                dist = tuple(map(int, coos.split(",")))
                obj2 = line.split("from")[1].strip()
                eqs.append(symbols[obj][0] - (symbols[obj2][0] + dist[0]))
                eqs.append(symbols[obj][1] - (symbols[obj2][1] + dist[1]))
            else:
                raise ValueError(f"Unrecognized line format: {line}")

        all_symbols = list(chain.from_iterable(symbols.values()))

        answer = linsolve(eqs, all_symbols)
        sol_tuple = list(answer)[0]
        dict_result = dict(zip(all_symbols, sol_tuple[: len(all_symbols)]))
        answer = ",".join(
            map(str, [dict_result[Symbol("X_x")], dict_result[Symbol("X_y")]])
        )
        # c = Counter(obj for obj, _, _ in self.between)
        # for count, val in c.items():
        #     # if val == 3:
        #     #     print(count, val)
        #     #     for obj, obj1, obj2 in self.between:
        #     #         if obj == count:
        #     #             print(f"{obj} is between {obj1} and {obj2}")
        #     #             print(f"{obj1} coordinates: {self.coordinates.get(obj1)}")
        #     #             print(f"{obj2} coordinates: {self.coordinates.get(obj2)}")
        #     if val == 2:
        #         print(count, val)
        #         bet = []
        #         for obj, obj1, obj2 in self.between:
        #             if obj == count:
        #                 bet.append(obj1)
        #                 bet.append(obj2)
        #                 print(f"{obj} is between {obj1} and {obj2}")
        #                 print(f"{obj1} coordinates: {self.coordinates.get(obj1)}")
        #                 print(f"{obj2} coordinates: {self.coordinates.get(obj2)}")
        #         bet_count = Counter(bet)
        #         if len(bet_count) == 3:
        #             print("overlap")
        #             overlapped = sorted(
        #                 [obj for obj, count in bet_count.items() if count == 1], key=len
        #             )
        #             print(f"Overlapped objects: {overlapped}")
        #             self.cleanup_overlapped(overlapped)

        # while True:
        #     to_remove = []
        #     new = []
        #     for i, (obj1, dist, obj2) in enumerate(self.from_):
        #         if obj1 in self.coordinates:
        #             self.coordinates[obj2] = (
        #                 self.coordinates[obj1][0] - dist[0],
        #                 self.coordinates[obj1][1] - dist[1],
        #             )
        #             to_remove.append(i)
        #             new.append(obj2)
        #     for i in reversed(to_remove):
        #         del self.from_[i]

        #     to_remove = []
        #     for i, (obj, obj1, obj2) in enumerate(self.between):
        #         if obj1 in self.coordinates and obj2 in self.coordinates:
        #             to_remove.append(i)
        #             self.coordinates[obj] = (
        #                 (self.coordinates[obj1][0] + self.coordinates[obj2][0]) // 2,
        #                 (self.coordinates[obj1][1] + self.coordinates[obj2][1]) // 2,
        #             )
        #             new.append(obj)
        #     for i in reversed(to_remove):
        #         del self.between[i]

        #     if not new:
        #         break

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

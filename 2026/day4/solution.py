from itertools import product
from pathlib import Path

from aoc_utils import *

INPUT_FILE = Path(__file__).parent / "input"


class Solution:
    def __init__(self):
        self.input = read_input(INPUT_FILE)

    def solve_part_1(self):
        answer = 0
        for line in self.input:
            bar_code = line.strip()
            chr_reqs = []
            for idx, char in enumerate(bar_code, start=0):
                if char in "roygbv":
                    chr_reqs.append((char, idx))
            if len(chr_reqs) < 2:
                answer += 1
                continue
            min_pat_len = len(set(char for char, _ in chr_reqs))
            for min_len in range(min_pat_len, len(bar_code) + 1):
                pats = product(bar_code, repeat=min_len)
                matching_pat = False
                for pat in pats:
                    for char, idx in chr_reqs:
                        if pat[idx % min_len] != char:
                            break
                    else:
                        matching_pat = True
                        answer += min_len
                        break
                if matching_pat:
                    break
        print(answer)
        return answer

    def solve_part_2(self):
        bar_code = "".join(line.strip() for line in self.input)
        chr_reqs = []
        for idx, char in enumerate(bar_code, start=0):
            if char in "roygbv":
                chr_reqs.append((char, idx))
        min_pat_len = len({char for char, _ in chr_reqs})
        for min_len in range(min_pat_len, len(bar_code) + 1):
            min_chr_reqs = {}
            for chr, idx in chr_reqs:
                if chr not in min_chr_reqs:
                    pos_in_pat = idx % min_len
                    if min_chr_reqs.get(pos_in_pat, chr) != chr:
                        break
                    min_chr_reqs[pos_in_pat] = chr
                    if len(min_chr_reqs) > min_len:
                        break
            else:
                answer = min_len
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

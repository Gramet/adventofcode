# adventofcode

My solution for Advent of Code problems

# Completion
<!-- begin-year-badge -->
[![](https://img.shields.io/badge/2015-0%20stars-ef0f14)](./2015)
[![](https://img.shields.io/badge/2016-0%20stars-ef0f14)](./2016)
[![](https://img.shields.io/badge/2017-0%20stars-ef0f14)](./2017)
[![](https://img.shields.io/badge/2018-26%20stars-5c6e1f)](./2018)
[![](https://img.shields.io/badge/2019-50%20stars-239323)](./2019)
[![](https://img.shields.io/badge/2020-50%20stars-239323)](./2020)
[![](https://img.shields.io/badge/2021-50%20stars-239323)](./2021)
[![](https://img.shields.io/badge/2022-50%20stars-239323)](./2022)
[![](https://img.shields.io/badge/2023-50%20stars-239323)](./2023)
[![](https://img.shields.io/badge/2024-50%20stars-239323)](./2024)
[![](https://img.shields.io/badge/2025-24%20stars-626a1e)](./2025)
[![](https://img.shields.io/badge/2026-14%20stars-83551c)](./2026)
<!-- end-year-badge -->

# Install

Requires [uv](https://docs.astral.sh/uv/).

1. Get your AoC session cookie and put it in a `.env` at the repository root (`session=XXXXX`).
2. Also set your email in `.env`; it's sent in the request headers (`email=XXXXX`).
3. Install the dependencies (including the dev tools pytest and ruff) with `uv sync`.

## Helpers

The project installs a typer-based CLI named `aoc`. Run it with `uv run aoc ...`, or activate the environment once with `source .venv/bin/activate` and call `aoc` directly. Run every command from the repository root.

- `aoc prepare 2022`: creates a directory for each day of 2022 from the template in `year_template`.
- `aoc download 1 2022`: downloads the input for day 1 of 2022 (run `aoc prepare` for that year first).
- `aoc run 1 2022`: runs `solution.py` for day 1 of 2022.
- `aoc submit 3 1 2022`: submits the answer to part 1 of day 3 of 2022.
- `aoc get-stars`: updates the star badges in this README.

`day` and `year` default to today's date, and `part` defaults to 1. Run `aoc --help` for details.

## Workflow

- When the puzzle unlocks, run `uv run aoc download`.
- Implement your solution in the `solve_part_1` and `solve_part_2` methods of that day's `solution.py`.
- Check it with `uv run aoc run`.
- When you're satisfied with a part, submit it with `uv run aoc submit` (part 1) or `uv run aoc submit <day> 2` (part 2). Any message from AoC is printed in the terminal.

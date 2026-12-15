from typing import Optional

from .utils import load_data


def solve(puzzle_to_solve: Optional[int] = None, use_example: bool = False) -> tuple:
    data = load_data("./data/day7_example.csv")

    puzzle1 = None
    puzzle2 = None

    if puzzle_to_solve == 1 or puzzle_to_solve is None:
        pass

    if puzzle_to_solve == 2 or puzzle_to_solve is None:
        pass

    return (puzzle1, puzzle2)

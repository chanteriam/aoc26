from typing import Optional

from src.utils import load_data


def solve(puzzle_to_solve: Optional[int] = None, use_example: bool = False) -> tuple:
    fp = "./data/day7_example.csv" if use_example else "./data/day7.csv"
    data = load_data(fp)

    puzzle1 = None
    puzzle2 = None

    if puzzle_to_solve == 1 or puzzle_to_solve is None:
        pass

    if puzzle_to_solve == 2 or puzzle_to_solve is None:
        pass

    return (puzzle1, puzzle2)

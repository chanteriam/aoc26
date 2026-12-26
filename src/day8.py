from typing import Optional
from copy import deepcopy

from src.utils import load_data

def solve(puzzle_to_solve: Optional[int] = None, use_example: bool = False) -> tuple:
    data = load_data("./data/day6_example.txt").splitlines()

    puzzle1 = None
    puzzle2 = None

    return (puzzle1, puzzle2)
from typing import Optional
from copy import deepcopy

from src.utils import load_data

def solve(puzzle_to_solve: Optional[int] = None, use_example: bool = False) -> tuple:
    fp = "./data/day8_example.txt" if use_example else "./data/day8.txt"
    data = load_data(fp).splitlines()

    puzzle1 = None
    puzzle2 = None

    return (puzzle1, puzzle2)
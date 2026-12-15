from typing import Optional

from src.utils import load_data

def calc_day1(
        data: str, 
        highest: bool = True, 
        n_top: int = 3
    ) -> int:
    data_lst = data.split("\n")
    data_map: dict = {}
    for container_id in data_lst:
        container_id_int = int(container_id)
        data_map[container_id_int] = data_map.get(container_id_int, 0) + 1

    sorted_data_map = dict(sorted(data_map.items(), key=lambda x: x[1], reverse=highest))
    data_map_keys = list(sorted_data_map.keys())
    
    top_calculation = 1
    for i in range(n_top):
        top_calculation *= data_map_keys[i]

    return top_calculation

def solve(puzzle_to_solve: Optional[int] = None, use_example: bool = False) -> tuple:
    data = load_data("./data/day1.csv")

    puzzle1 = None
    puzzle2 = None

    if puzzle_to_solve == 1 or puzzle_to_solve is None:
        puzzle1 = calc_day1(data)
    
    if puzzle_to_solve == 2 or puzzle_to_solve is None:
        puzzle2 = calc_day1(data, highest=False)

    return (puzzle1, puzzle2)
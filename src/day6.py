from typing import Optional

from src.utils import load_data

def parse_connections(data: list[str]) -> dict:
    connection_map = {}
    for line in data:
        starting_light_id, connections = line.split("-")
        connections_lst = [
            int(connection) for connection in connections.split(",")
        ]
        connection_map[int(starting_light_id)] = connections_lst

    return connection_map

def solve(puzzle_to_solve: Optional[int] = None) -> tuple:
    data = load_data("./data/day6.txt").splitlines()

    puzzle1 = None
    puzzle2 = None

    if puzzle_to_solve == 1 or puzzle_to_solve is None:
        pass

    if puzzle_to_solve == 2 or puzzle_to_solve is None:
        pass

    return (puzzle1, puzzle2)
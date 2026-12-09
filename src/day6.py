from src.utils import load_data

def parse_connections(data: list[str]) -> list[int]:
    connection_map = dict[int, list[int]]
    for line in data:
        starting_light_id, connections = line.split("-")
        connections_lst = [int(connection) for connection in connections.split(",")]
        connection_map[int(starting_light_id)] = connections_lst
    pass

def solve(puzzle_to_solve: int = None) -> tuple:
    data = load_data("./data/day6.txt").splitlines()

    puzzle1 = None
    puzzle2 = None

    if puzzle_to_solve == 1 or puzzle_to_solve is None:
        pass

    if puzzle_to_solve == 2 or puzzle_to_solve is None:
        pass

    return (puzzle1, puzzle2)
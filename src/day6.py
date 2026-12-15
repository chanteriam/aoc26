from typing import Optional
from copy import deepcopy

from src.utils import load_data

MAX_ORTHOGONAL_EDGES = 4

def parse_connections(data: list[str]) -> dict:
    """
    Create an adjacency map for the connections.
    """
    connection_map = {}
    for line in data:
        starting_light_id, connections = line.split("-")
        starting_light_id = int(starting_light_id)
        connections_to_add = [int(connection) for connection in connections.split(",")]
        starting_id_conn_set = connection_map.get(starting_light_id) or set()

        # set up bidirectional connection
        for conn in connections_to_add:
            starting_id_conn_set.add(conn)

            conn_conn_set = connection_map.get(conn) or set()
            conn_conn_set.add(starting_light_id)
            connection_map[conn] = conn_conn_set

        # link connections with existing id
        connection_map[starting_light_id] = starting_id_conn_set

    return dict(sorted(connection_map.items(), key=lambda item: len(item[1])))

def find_middle(connection_map: dict) -> int:
    """
    Finds the middle of a graph by peeling back the corners and edges.
    """
    if len(connection_map) % 2 == 0:
        print("Error: Even maps don't have middle values")
        return -1

    remaining_id_conn_map = deepcopy(connection_map)

    while len(remaining_id_conn_map) > 1:
        # remove the corners and edges
        edge_corner_ids = set(
            [
                conn_id
                for conn_id, v in remaining_id_conn_map.items()
                if len(v) < MAX_ORTHOGONAL_EDGES
            ]
        )

        # remove corner and edge ids
        for ec in edge_corner_ids:
            remaining_id_conn_map.pop(ec)

        for _, rem_id_set in remaining_id_conn_map.items():
            for ec in edge_corner_ids:
                if ec in rem_id_set:
                    rem_id_set.remove(ec)

    return list(remaining_id_conn_map.keys())[0]

def solve(puzzle_to_solve: Optional[int] = None) -> tuple:
    data = load_data("./data/day6.txt").splitlines()

    puzzle1 = None
    puzzle2 = None

    connection_map = parse_connections(data)

    if puzzle_to_solve == 1 or puzzle_to_solve is None:
        puzzle1 = find_middle(connection_map)

    if puzzle_to_solve == 2 or puzzle_to_solve is None:
        pass

    return (puzzle1, puzzle2)

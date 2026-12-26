from typing import Optional
from copy import deepcopy

from src.utils import load_data

MAX_ORTHOGONAL_EDGES = 4


def draw_adjacency_map(connection_map: dict):
    """
    Not required but do as an exercise
    """
    pass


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

def find_corner_edge_pieces(connection_map: dict, find_edge: bool = False) -> dict:
    CORNER_CONN_CNT = 2
    EDGE_CONN_CNT = 3
    if find_edge:
        return {k: v for k, v in connection_map.items() if len(v) == EDGE_CONN_CNT}
        
    return {k: v for k, v in connection_map.items() if len(v) == CORNER_CONN_CNT}
    

def peel_grid(connection_map: dict) -> dict:
    remaining_id_conn_map = deepcopy(connection_map)
    edge_corner_ids = set(
        [
            conn_id
            for conn_id, v in connection_map.items()
            if len(v) < MAX_ORTHOGONAL_EDGES
        ]
    )
    # remove corner and edge ids
    for ec in edge_corner_ids:
        remaining_id_conn_map.pop(ec)

    return remaining_id_conn_map

def find_id_coords(connection_map: dict, base_coords: dict, id_to_find: int) -> tuple:
    base_coord_connections = {coord : connection_map[coord] for coord in base_coords}
    target_coord_connections: set = connection_map[id_to_find]

    cur_connection_map = deepcopy(connection_map)
    peel_depth = 0

    coord_found = False
    while not coord_found:

        # are any of the base IDs edges or corners?
        edges = find_corner_edge_pieces(connection_map, True)
        corners = find_corner_edge_pieces(connection_map)

        edge_base_ids = set(base_coords.keys()) & set(edges.keys())
        corner_base_ids = set(base_coords.keys()) & set(corners.keys())


        if not (bool(edge_base_ids) or bool(corner_base_ids)):
           cur_connection_map = peel_grid(cur_connection_map)
           continue

    # find overlapping connections
    overlapping_base_coords = set()
    for coord, connections in base_coord_connections.items():
        if bool(target_coord_connections & connections):
            overlapping_base_coords.add(coord)
    
    # find corners and edges
    _, corner_pieces = find_corner_edge_pieces(connection_map, True)
    _, edge_pieces = find_corner_edge_pieces(connection_map)

    base_coords_corners = set(base_coords.keys()) & set(corner_pieces.keys())
    if base_coords_corners:
        base_light_id = base_coords_corners.pop()
        base_light_id_coord = base_coords[base_light_id]
    
    return (0, 0)


def solve(puzzle_to_solve: Optional[int] = None, use_example: bool = False) -> tuple:
    fp = "./data/day6_example.txt" if use_example else "./data/day6.txt"
    data = load_data(fp).splitlines()

    puzzle1 = None
    puzzle2 = None

    connection_map = parse_connections(data)

    if puzzle_to_solve == 1 or puzzle_to_solve is None:
        puzzle1 = find_middle(connection_map)

    if puzzle_to_solve == 2 or puzzle_to_solve is None:
        base_coords = {
            1: (11, 20),  # (47, 30)
            2: (10, 22),  # (29, 59)
            3: (12, 20),  # (56, 35)
        }
        id_to_find = 7  # 2026
        coords = find_id_coords(base_coords, connection_map, id_to_find)
        pass

    return (puzzle1, puzzle2)

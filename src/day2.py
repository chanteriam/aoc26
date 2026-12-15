from typing import Optional

from src.utils import load_data
from constants import COLORS, NUM_COLORS, FINAL_COLOR_IDX

def get_dist_between(cur_pos: str, next_pos: str) -> int:
    """
    Gets the distance between two positions
    """
    # get the position indices
    cur_pos_idx = COLORS.index(cur_pos)
    nex_pos_idx = COLORS.index(next_pos)    

    dist_between = ((nex_pos_idx - cur_pos_idx + FINAL_COLOR_IDX) % 6) + 1

    if dist_between > NUM_COLORS :
        dist_between = dist_between%NUM_COLORS

    return dist_between

def get_dist_travelled(instructions):
    distance_travelled = 0
    initial_pos = COLORS[0]
    cur_pos = initial_pos
    
    for next_pos in instructions:
        dist_between = get_dist_between(cur_pos, next_pos)  
        cur_pos = next_pos
        distance_travelled += dist_between

    return distance_travelled

def rearrange_instructions(instructions: str):
    cur_pos = COLORS[0]
    rearranged = ""
    cur_pos = "r"

    remaining_instructions = instructions

    for _ in range(len(instructions)):
        i = 0
        max_dist_btw = 0
        max_dist_btw_idx = -1

        while i < len(remaining_instructions):
            next_pos = remaining_instructions[i]
            dist_btw = get_dist_between(cur_pos, next_pos)

            if dist_btw > max_dist_btw:
                max_dist_btw = dist_btw
                max_dist_btw_idx = i
                max_dist_btw_pos = next_pos
            i+=1

        rearranged+=max_dist_btw_pos
        remaining_instructions = remaining_instructions[:max_dist_btw_idx] + remaining_instructions[max_dist_btw_idx+1:]
        cur_pos = max_dist_btw_pos

    return rearranged

def solve(puzzle_to_solve: Optional[int] = None, use_example: bool = False) -> tuple:
    data = load_data("./data/day2.csv")

    puzzle1 = None
    puzzle2 = None
    
    if puzzle_to_solve == 1 or puzzle_to_solve is None:
        puzzle1 = get_dist_travelled(data)
    
    if puzzle_to_solve == 2 or puzzle_to_solve is None:
        puzzle2 = get_dist_travelled(rearrange_instructions(data))

    return (puzzle1, puzzle2)

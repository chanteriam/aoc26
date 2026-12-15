from typing import Optional

from src.utils import load_data

def is_tree(pos: tuple, tree_map: list[str]) -> bool:
    """
    Determines if a position is a tree.

    A position is a tree if 1) it is within the bounds of the tree map
    and 2) the symbol at that position is a hash (#).
    """
    row, col = pos
    if (row >= 0 and row < len(tree_map)) and (col >= 0 and col < len(tree_map[row])):
        symbol = tree_map[row][col]
        return symbol == "#"
    return False

def get_num_squares(top_left_corner_pos: tuple, tree_map: list[str], include_rotated=False) -> int:
    """
    Counts the number of squares within a tree map, where a square is a section 
    of map that has a hash(#) at four corners of equal width.
    """
    top_left_corner_row, top_left_corner_col = top_left_corner_pos
    tree_map_width = len(tree_map)

    num_squares = 0
    cur_row_offset = 0

    # account for rotated offset rows, if applicable
    for top_right_corner_row in range(top_left_corner_row+cur_row_offset, tree_map_width):

        # get top right corner
        for top_right_corner_col in range(top_left_corner_col+1, tree_map_width):
            if is_tree((top_right_corner_row, top_right_corner_col), tree_map):

                # get bottom left corner
                tree_square_width = top_right_corner_col - top_left_corner_col
                bottom_left_corner_row = top_left_corner_row + tree_square_width
                bottom_left_corner_col = top_left_corner_col - cur_row_offset
                
                if is_tree((bottom_left_corner_row,bottom_left_corner_col), tree_map): 

                    # get bottom right corner
                    bottom_right_corner_row = top_right_corner_row + tree_square_width
                    bottom_right_corner_col = top_right_corner_col-cur_row_offset
                    if is_tree((bottom_right_corner_row,bottom_right_corner_col), tree_map):
                        num_squares += 1 
        
        if not include_rotated:
            break
        cur_row_offset+=1

    return num_squares

def count_squares(tree_map: list[str], include_rotated=False) -> int:
    num_squares = 0

    for i, row in enumerate(tree_map):
        for j in range(len(row)):
            if is_tree((i, j), tree_map):
                num_squares += get_num_squares((i, j), tree_map, include_rotated) 
    return num_squares
         
def solve(puzzle_to_solve: Optional[int] = None, use_example: bool = False) -> tuple:
    data = load_data("./data/day3.csv").splitlines()
    
    puzzle1 = None
    puzzle2 = None

    if puzzle_to_solve == 1 or puzzle_to_solve is None:
        puzzle1 = count_squares(data)
    
    if puzzle_to_solve == 2 or puzzle_to_solve is None:
        puzzle2 = count_squares(data, True)

    return (puzzle1, puzzle2)

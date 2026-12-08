from typing import Optional

from .button_parser import main as parse_buttons
from src.utils import load_data

def permutation_with_repetition(perm_elems: list[str], n: int = 3) -> list[list[str]]:
    """
    Recursively creates a list of permutations with repetition based on the input and 
    desired number of elements in the final set.

    Example:
        input: ['a', 'b', 'c']
        n: 3

        returns [
            ('a', 'a', 'a')
            ('b', 'b', 'b')
            ('c', 'c', 'c')

            ('a', 'b', 'b')
            ('b', 'c', 'c')
            ('c', 'a', 'a')

            ('a', 'a', 'b')
            ('b', 'b', 'c')
            ('c', 'c', 'a')
            etc
        ]
        which is a total of n * n 
        (where n is the size of the input list and the total number of n's being multiplied is num_repeats)

        # Source - https://www.geeksforgeeks.org/python/combinations-in-python-without-using-itertools/
    """
    if n == 0:
        return [[]]
    
    perms =[]
    for i in range(0, len(perm_elems)):
        
        elem = perm_elems[i]
        
        remaining_elems_combos = permutation_with_repetition(perm_elems, n-1)
        for perm in remaining_elems_combos:
             perms.append([elem, *perm])          
    return perms

def calculate_puzzle_1(buttons: list[str], n_buttons_pressed: int = 3) -> int:
    button_press_numbers = set()
    known_values = {} # maps combos to known outputs

    button_press_combos = permutation_with_repetition(buttons, n_buttons_pressed)
    for combo in button_press_combos:
        current_display = 0
        for i in range(len(combo)):
            combo_sequence = "".join(combo[:i+1])
            if combo_sequence in known_values:
                current_display = known_values[combo_sequence]
                continue
            
            if combo_sequence in known_values:
                next_display_value = known_values[combo_sequence]
            else:
                next_display_value = parse_buttons(combo[:i+1], current_display)
                known_values[combo_sequence] = next_display_value

            if next_display_value != current_display:
                current_display = next_display_value

            button_press_numbers.add(current_display)

    button_press_sum = 0
    for num in button_press_numbers:
        button_press_sum += num

    return button_press_sum

def calculate_puzzle2(buttons: list[str], n_repeats: int = 0):
    to_visit = set({0})
    visited = set[int]()

    while len(to_visit) > 0:
        current_value = to_visit.pop()

        for button in buttons:
            next_value = parse_buttons([button], current_value, print_result=False)
            if next_value <= 9999 and next_value not in visited and next_value != current_value:
                to_visit.add(next_value)
        
        visited.add(current_value)

    sum = 0
    for num in visited:
        sum += num

    return sum

def solve(puzzle_to_solve: int = 0) -> tuple:
    data = load_data("./data/day5.csv").split(" ")

    puzzle1 = None
    puzzle2 = None

    print(f"Puzzle to solve: {puzzle_to_solve}")


    if puzzle_to_solve == 1 or puzzle_to_solve == 0:
        puzzle1 = calculate_puzzle_1(data)
        print(f"Puzzle 1: {puzzle1}")

    if puzzle_to_solve == 2 or puzzle_to_solve == 0:
        puzzle2 = calculate_puzzle2(data)

    return (puzzle1, puzzle2)

solve(1)

if __name__=="__main__":
    puzzle1, puzzle2 = solve()
    
    if puzzle1:
        print(f">> Puzzle 1: {puzzle1}")
    if puzzle2:
        print(f">> Puzzle 2: {puzzle2}")
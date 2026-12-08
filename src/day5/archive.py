from itertools import product
from typing import Optional
import re
import math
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

def convert_base_value(value_to_convert: int, base: int=8):
    """
    Converts a number from base 10 to `base`. Defaults to octal.
    """
    if value_to_convert == 0:
        return 0
    
    # how many of base fit into the number
    base_exp = int(math.log10(value_to_convert) // math.log10(base))
    
    # if there is no remainder, i.e. the value is less than 8
    if base_exp == 0:
        return value_to_convert % base

    converted = ""
    remainder = value_to_convert
    for i in reversed(range(base_exp+1)):
        converted += str(remainder // base**i)
        remainder = remainder % base**i

    return int(converted)

def get_digits(button: str) -> list[int]:
    """
    Get the digits from a string
    """
    digit_strs = re.findall(r'\d+', button)
    return [int(digit) for digit in digit_strs]

def parse_button_actions(current_display: int, input_button: str):
    """
    Parses the actions of the elve's microwave buttons.
    """
    button_pattern_map = {
        "[A]": r"\[[0-9]+\]",
        "[*A]": r"\[\*[0-9]+\]",
        "[/A]": r"\[\/[0-9]+\]",
        "[A->B]": r"\[\d->\d\]",
        "[oct]": r"\[oct\]",
        "[bksp]": r"\[bksp\]"
    }

    button_action_map = {
        "[A]": lambda current_display, button: get_digits(button)[0] if current_display == 0 else int(str(current_display) + str(get_digits(button)[0])),
        "[*A]": lambda current_display, button: 0 if current_display == 0 else current_display*get_digits(button)[0],
        "[/A]": lambda current_display, button: 0 if current_display == 0 else current_display//get_digits(button)[0],
        "[A->B]": lambda current_display, button: int(str(current_display).replace(str(get_digits(button)[0]), str(get_digits(button)[1]))),
        "[oct]": lambda current_display, _: convert_base_value(current_display),
        "[bksp]": lambda current_display, _: 0 if len(str(current_display)) == 1 else int(str(current_display)[:-1])
    }

    for button_type, pattern in button_pattern_map.items():
        if re.search(pattern, input_button):
            # use this button type's function
            return button_action_map[button_type](current_display, input_button)

    return 0 # no button match

def calc_button_presses(
        combo: list[str], 
        known_values: dict[str, int], 
        button_press_numbers: set[int]
    ) -> int:
    current_display = 0
    for i, button in enumerate(combo):
        combo_sequence = "".join(combo[:i+1])
        
        if combo_sequence in known_values:
            next_display_value = known_values[combo_sequence]
        else:
            next_display_value = parse_button_actions(current_display, button)
            known_values[combo_sequence] = next_display_value

        # constrain values to 4 digits
        if next_display_value // 10000 > 0:
            next_display_value = current_display
        else:
            current_display = next_display_value
        button_press_numbers.add(current_display)

    return current_display

def get_button_press_sums(buttons: list[str], n_buttons_pressed: int = 3) -> int:
    button_press_numbers = set()
    known_values = {} # maps combos to known outputs

    button_press_combos = permutation_with_repetition(buttons, n_buttons_pressed)
    for combo in button_press_combos:
        current_display = 0
        for i, button in enumerate(combo):
            combo_sequence = "".join(combo[:i+1])
            
            if combo_sequence in known_values:
                next_display_value = known_values[combo_sequence]
            else:
                next_display_value = parse_button_actions(current_display, button)
                known_values[combo_sequence] = next_display_value

            button_press_numbers.add(current_display)

    button_press_sum = 0
    for num in button_press_numbers:
        button_press_sum += num

    return button_press_sum
            
def eval_buttons(buttons_str: str, current_val: int = 0) -> int:
    """
    Evaluates a string of button inputs.
    Example input: "[bksp] [oct]"
    """
    new_value = current_val
    buttons_lst = buttons_str.split(" ")
    for button in buttons_lst:
        new_value = parse_button_actions(new_value, button)

    return new_value


def solve_puzzle_2(buttons: list[str], max_repeats: int = 3) -> int:
    button_combo_value_map = {
        button: parse_button_actions(0, button) for button in buttons
    }
    button_press_numbers = {int(v) for _, v in button_combo_value_map.items()}
    num_buttons = len(buttons)

    for i in range(num_buttons):
        current_value = 0
        button_combo = [buttons[i]]
        for j in range(num_buttons):
            button_combo.append(buttons[j])
            button_combo_str = "".join(button_combo)

            next_value = calc_button_presses(button_combo, button_combo_value_map, button_press_numbers)

            
            if next_value > 9999:
                continue # this button combo probably won't go much further

            print(f"{current_value} -> {button_combo_str} -> {next_value}")
            
            button_combo_value_map[button_combo_str] = next_value
            current_value = next_value
            button_combo.append(buttons[j])
            button_press_numbers.add(current_value or 0)



    return 0

def solve(puzzle_to_solve: Optional[int] = None) -> tuple:
    data = load_data("./data/day5.csv").split(" ")

    puzzle1 = None
    puzzle2 = None

    if puzzle_to_solve == 1 or puzzle_to_solve is None:
        puzzle1 = get_button_press_sums(data)
    
    if puzzle_to_solve == 2 or puzzle_to_solve is None:
        puzzle2 = get_button_press_sums(data)

    return (puzzle1, puzzle2)
from itertools import product
from typing import Optional
import re
import math
import argparse

parser = argparse.ArgumentParser(
    description="Parse arguments for the AOC day 5 button parser."
)


def get_digits(button: str) -> list[int]:
    """
    Get the digits from a string
    """
    digit_strs = re.findall(r"\d+", button)
    return [int(digit) for digit in digit_strs]


def convert_base_value(value_to_convert: int, base: int = 8):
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
    for i in reversed(range(base_exp + 1)):
        converted += str(remainder // base**i)
        remainder = remainder % base**i

    return int(converted)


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
        "[bksp]": r"\[bksp\]",
    }

    button_action_map = {
        "[A]": lambda current_display, button: (
            get_digits(button)[0]
            if current_display == 0
            else int(str(current_display) + str(get_digits(button)[0]))
        ),
        "[*A]": lambda current_display, button: (
            0 if current_display == 0 else current_display * get_digits(button)[0]
        ),
        "[/A]": lambda current_display, button: (
            0 if current_display == 0 else current_display // get_digits(button)[0]
        ),
        "[A->B]": lambda current_display, button: int(
            str(current_display).replace(
                str(get_digits(button)[0]), str(get_digits(button)[1])
            )
        ),
        "[oct]": lambda current_display, _: convert_base_value(current_display),
        "[bksp]": lambda current_display, _: (
            0 if len(str(current_display)) == 1 else int(str(current_display)[:-1])
        ),
    }

    for button_type, pattern in button_pattern_map.items():
        if re.search(pattern, input_button):
            # use this button type's function
            return button_action_map[button_type](current_display, input_button)

    return 0  # no button match


def main(buttons: list[str], current_value: int = 0, print_result: bool=False) -> int:
    button_str = "-> ".join(buttons)
    next_value = current_value
    for button in buttons:
        next_value = parse_button_actions(next_value, button)
    if print_result:
        print(f"{current_value} -> {button_str} -> {next_value}")

    return next_value


if __name__ == "__main__":
    parser.add_argument(
        "-b",
        "--buttons",
        type=str,
        nargs="+",
        help="Buttons to evaluate, as a list separated by spaces",
    )
    parser.add_argument(
        "--current-value", type=int, help="Starting value for the button"
    )
    parser.add_argument('--print', action=argparse.BooleanOptionalAction)

    args = parser.parse_args()

    buttons = args.buttons
    current_value = args.current_value
    print_result = args.print

    main(buttons, current_value, print_result)

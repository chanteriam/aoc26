from typing import Optional

from src.utils import load_data

WILDCARD_COLOR = "?"

def calc_instruc_length(barcode: str) -> int:
    if len(barcode) == 0:
        return 0

    for instruction_length in range(1, len(barcode)): # max # instructions is barcode length
        instructions = ["" for _ in range(len(barcode))]
        found_instruction=True
        for i, char in enumerate(barcode):
            if char != WILDCARD_COLOR:
                character_instruction_idx = i % instruction_length
                if instructions[character_instruction_idx] == "":
                    instructions[character_instruction_idx] = char
                    
                elif instructions[character_instruction_idx] != char:
                    found_instruction = False
                    instructions[character_instruction_idx] = ""
                    break
        if found_instruction:
            return instruction_length

    return len(barcode)


def calc_num_instructions(barcodes: list[str]) -> int:
    num_instructions = 0
    for barcode in barcodes:
        num_instructions += calc_instruc_length(barcode)

    return num_instructions

def solve(puzzle_to_solve: Optional[int] = None, use_example: bool = False) -> tuple:
    data = load_data("./data/day4.csv")

    puzzle1 = None
    puzzle2 = None

    if puzzle_to_solve == 1 or puzzle_to_solve is None:
        puzzle1 = calc_num_instructions(data.splitlines())

    if puzzle_to_solve == 2 or puzzle_to_solve is None:
        puzzle2 = calc_num_instructions([data.replace("\n", "")])

    return (puzzle1, puzzle2)

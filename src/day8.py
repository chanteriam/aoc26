from typing import Optional
from copy import deepcopy

from src.utils import load_data

NUM_INPUT_LINES = 3

def extend_seed(
        orig_seed: str, 
        cur_step: int, 
        debug: bool
    ) -> str:
    cur_seed = orig_seed
    
    # get reversed step substring
    start_idx = cur_step-1
    end_idx = start_idx + cur_step
    seed_extension = cur_seed[start_idx:end_idx][::-1]
    
    # add extension
    cur_seed += seed_extension

    # debugging steps
    if (debug):
        print(f"Step: {cur_step}")
        print(orig_seed)
        
        seed_start_pointer = f"{' '*start_idx}^"
        seed_end_pointer = f"{' '*(len(seed_extension)-2)}^" if cur_step > 1 else ""
        extension_start_pointer = f"{' '*(len(orig_seed)-end_idx)}v"
        extension_end_pointer = f"{' '*(len(seed_extension)-2)+'v'}" if cur_step > 1 else ""
        
        print(f"{seed_start_pointer}{seed_end_pointer}{extension_start_pointer}{extension_end_pointer}")
        print(cur_seed)
        print()

    return cur_seed

def find_pword(
        seed: str, 
        pword_start: int, 
        pword_len: int,
        debug: bool = False
    ) -> str:
    target_seed_len = pword_start + pword_len
    pword_start_idx = pword_start-1
    cur_seed = seed
    cur_step = 1

    while len(cur_seed) < target_seed_len:
        cur_seed = extend_seed(cur_seed, cur_step, debug)
        cur_step += 1

    return cur_seed[pword_start_idx:pword_start_idx+pword_len]

def get_pword_params(data: list[str]) -> tuple[str, int, int]:
    # validate input
    if len(data) > NUM_INPUT_LINES or len(data) <= 0:
        print("ERROR: Incorrect input format.")
        print("Input should be in the form:")
        print("\tSeed: <str>")
        print("\tPassword start: <int>")
        print("\tPassword length: <int>")
        print("Received:")
        print(data)
        return ("", 0, 0)

    seed, pword_start, pword_len = data[:NUM_INPUT_LINES]
    seed = seed.split(":")[-1].strip()
    pword_start = int(pword_start.split(":")[-1].strip())
    pword_len = int(pword_len.split(":")[-1].strip())

    return (seed, pword_start, pword_len)

def solve(puzzle_to_solve: Optional[int] = None, use_example: bool = False) -> tuple:
    fp = "./data/day8_example.txt" if use_example else "./data/day8.txt"
    data = load_data(fp).splitlines()
    seed, pword_start, pword_len = get_pword_params(data)

    puzzle1 = None
    puzzle2 = None

    if puzzle_to_solve == 1 or puzzle_to_solve is None:
        puzzle1 = find_pword(seed, pword_start, pword_len)
    

    return (puzzle1, puzzle2)
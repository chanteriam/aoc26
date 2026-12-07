import argparse
from src import *

parser = argparse.ArgumentParser(description="Parses input for the advent of code 2026 solutions.")

SOLUTIONS = [
    day1, 
    day2, 
    day3,
    day4,
    day5,
]

def display_day_solutions(day_solution_idx: int):
    print(f"Day: {day_solution_idx+1}")
    puzzle1, puzzle2 = SOLUTIONS[day_solution_idx]()
            
    print(f">> Puzzle 1: {puzzle1}")
    print(f">> Puzzle 2: {puzzle2}")
    print()

def main():
    print("Advent of code 2026 solutions")
    available_days_str = f"{', '.join([str(i+1) for i in range(len(SOLUTIONS))])}"
    parser.add_argument(
        "--day", 
        type=int, 
        help=f"Specify which day's solutions you want to see. If empty, runs all the solutions. Days available: {available_days_str}"
    )

    args = parser.parse_args()
    day = args.day
    if day > len(SOLUTIONS) or day <= 0:
        print(f"Error: Invalid day inputted. --day must be one of these days: {available_days_str}")
        return -1
    if day:
        display_day_solutions(day-1)
    else:
        for i in range(len(SOLUTIONS)):
            display_day_solutions(i)

if __name__=="__main__":
    main()

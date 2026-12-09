import argparse
from src import *

parser = argparse.ArgumentParser(description="Parses input for the advent of code 2026 solutions.")

SOLUTIONS = [
    day1, 
    day2, 
    day3,
    day4,
    day5,
    day6
]

def display_day_solutions(day_solution_idx: int, puzzle: int = 0):
    print(f"Day: {day_solution_idx+1}")

    puzzle1, puzzle2 = SOLUTIONS[day_solution_idx](puzzle or None)
            
    if puzzle1:
        print(f">> Puzzle 1: {puzzle1}")
    if puzzle2:
        print(f">> Puzzle 2: {puzzle2}")

def main():
    print("Advent of code 2026 solutions")
    available_days_str = f"{', '.join([str(i+1) for i in range(len(SOLUTIONS))])}"
    parser.add_argument(
        "--day", 
        type=int, 
        help=f"Specify which day's solutions you want to see. If empty, runs all the solutions. Days available: {available_days_str}"
    )

    parser.add_argument(
        "--puzzle",
        type=int,
        help="Specify which puzzle you want to print from the specific day (1 or 2). If no --day is specified, this does nothing."
    )

    args = parser.parse_args()
    day = args.day
    puzzle = args.puzzle

    if day and (day > len(SOLUTIONS) or day <= 0):
        print(f"Error: Invalid day inputted. --day must be one of these days: {available_days_str}")
        return -1

    if puzzle and puzzle not in [1,2]:
        print("Error: Invalid puzzle number inputted. --puzzle must be one of [1, 2]")
        return -1
    
    if day:
        display_day_solutions(day-1, puzzle)
    else:
        for i in range(len(SOLUTIONS)):
            display_day_solutions(i)

if __name__=="__main__":
    main()

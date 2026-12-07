from src import *

def main():
    print("Advent of code 2026 solutions")

    solutions = [
        # day1, 
        # day2, 
        # day3,
        # day4,
        day5,
    ]

    for i, solution_func in enumerate(solutions):
        print(f"Day {i+1}")
        
        puzzle1, puzzle2 = solution_func()
        
        print(f">> Puzzle 1: {puzzle1}")
        print(f">> Puzzle 2: {puzzle2}")
        print()

if __name__=="__main__":
    main()

#!/usr/bin/env python3
from src import MazeManager
from sys import argv


def display_input_choice() -> None:
    print()
    print("=== A-Maze-ing ==")
    print("G: Re-generate a new maze")
    print("P: Show/Hide solution path (entry to exit)")
    print("C: Change color set")
    print("Q: Quit program")


def main() -> None:
    args = argv
    if 1 > len(args) > 2:
        print("Please run a_maze_ing using this format: "
              "python3 a_maze_ing.txt <config_file.txt>\n"
              "Note that if no default_file name is given, "
              "'config.txt' will be used.")
        return
    manager = MazeManager()
    user_input = 'g'
    while True:
        match user_input:
            case 'g':
                manager.generate_maze()
                manager.display_maze()
            case 'p':
                manager.display_maze()  # show/hide path
            case 'c':
                manager.display_maze()  # change color
            case 'q':
                return
            case _:
                print("Unknown input. "
                      "Please select one of the suggested input below")
        display_input_choice()
        user_input = input("> ")
        user_input = user_input.lower()


if __name__ == "__main__":
    main()

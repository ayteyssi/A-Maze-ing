#!/usr/bin/env python3
from src import MazeManager
from sys import argv


def display_input_choice() -> None:
    """Dislays the possible choices of the main program"""
    print()
    print("=== A-Maze-ing ==")
    print("G <seed>: Re-generate a new maze, seed is an optionnal integer. "
          "If no seed is provided, a random seed is chosen")
    print("P: Show/Hide solution path (entry to exit)")
    print("C: Change color theme")
    print("Q: Quit program")


def main() -> None:
    """Executes the main program"""
    args = argv
    if 1 > len(args) > 2:
        print("Please run a_maze_ing using this format: "
              "python3 a_maze_ing.txt <config_file.txt>\n"
              "Note that if no default_file name is given, "
              "'config.txt' will be used.")
        return

    try:
        manager = MazeManager("config.txt")
    except Exception as e:
        print(e)
        return
    user_input = 'g'
    seed = None
    output_seed = None
    color_set = 0
    show_path = False

    while True:
        error = False
        match user_input:
            case 'g':
                output_seed = manager.generate_maze(seed)
                manager.display_maze(color_set, show_path)
            case 'p':
                if show_path is True:
                    show_path = False
                else:
                    show_path = True
                manager.display_maze(color_set, show_path)
            case 'c':
                if color_set == 2:
                    color_set = 0
                else:
                    color_set += 1
                manager.display_maze(color_set, show_path)
            case 'q':
                return
            case _:
                print("Invalid input. "
                      "Please select one of the suggested inputs below")
                error = True

        if error is False:
            print("seed =", output_seed)
        display_input_choice()
        user_input = input("> ")
        user_input = user_input.lower()

        if user_input.startswith('g'):
            g_input = user_input.split(' ')
            seed = None
            if len(g_input) >= 2:
                try:
                    seed = int(g_input[1])
                except ValueError:
                    print("Invalid seed, a random seed has been chosen")
            user_input = g_input[0]


if __name__ == "__main__":
    main()

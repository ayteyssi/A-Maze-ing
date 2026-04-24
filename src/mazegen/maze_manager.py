"""
The MazeManager class can do simple operations on a maze:

- Create the base structure of cells with __init__().
- Generate a random maze using DFS algorithm, solve it, and output
the result in a file with generate_maze().
- Display the maze in a convinient way in the terminal with
display_maze().

The 'real' maze's structure is a list of list of Cell which
can be access at MazeManager.maze.maze. Each cell have a boolean variable for
each wall (e.g: cell.north for the northen wall, ect...), a boolean to
know if the cell is part of the 42 printed in the middle (cell.in_42)
and a boolean to know if it's in the path when a maze is generated
(cell.in_path).
"""
from .maze import Maze
from .algo_maze_generation import generate_random_maze
from .rendering import output_maze
from typing import Optional
import random


class MazeManager:
    """A class to manage the whole maze structure"""
    def __init__(self,
                 width: int,
                 height: int,
                 entry: tuple[int, int],
                 exit_point: tuple[int, int],
                 output_file: str) -> None:
        self.config: dict = {
            "width": width,
            "height": height,
            "entry": entry,
            "exit": exit_point,
            "output_file": output_file
        }
        self.maze = Maze(self.config["width"],
                         self.config["height"],
                         self.config["entry"],
                         self.config["exit"])

    def generate_maze(self,
                      perfect: bool,
                      seed: Optional[int] = None) -> int:
        """
        Generates a random maze based on a given seed (or generates a
        random seed betwin int_32 min and max), solves it, and writes it
        in the required format in the output file
        """
        self.maze.reset_grid()
        if seed is None:
            seed = random.randint(-2147483648, 2147483647)
        generate_random_maze(self.maze, seed, perfect)
        self.maze.solve()
        self.output_in_file(self.config["output_file"])
        return seed

    def output_in_file(self, output_file: str) -> None:
        """Writes the formatted maze in the output file"""
        try:
            with open(output_file, "w") as f:
                f.write(self.maze.formatted_maze())
        except PermissionError:
            print("Can't create output file - Permission denied.")
        except OSError:
            print("An error occured building the output file.")

    def display_maze(self, color_set: int, show_path: bool) -> None:
        """prints the maze's structure in a convenient way in the terminal"""
        output_maze(self.maze, color_set, show_path)

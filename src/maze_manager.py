from .parser import MazeConfig, parse_config_file
from .maze import Maze
from .algo_maze_generation import generate_random_maze
from .rendering import output_maze
from typing import Optional
import random


class MazeManager:
    def __init__(self, config_file: str) -> None:
        self.config: MazeConfig = parse_config_file(config_file)
        self.maze = Maze(self.config.width,
                         self.config.height,
                         self.config.entry,
                         self.config.exit)

    def generate_maze(self, seed: Optional[int] = None) -> int:
        self.maze.reset_grid()
        if seed is None:
            seed = random.randint(-2147483648, 2147483647)
        generate_random_maze(self.maze, seed, self.config.perfect)
        self.maze.solve()
        self.output_in_file()
        return seed

    def output_in_file(self) -> None:
        try:
            with open(self.config.output_file, "w") as f:
                f.write(self.maze.formatted_maze())
        except PermissionError:
            print("Can't create output file - Permission denied.")
        except OSError:
            print("An error occured building the output file.")

    def display_maze(self, color_set: int, show_path: bool) -> None:
        output_maze(self.maze, color_set, show_path)

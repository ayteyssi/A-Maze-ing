from .parser import MazeConfig
from .maze import Maze
from .algo_maze_generation import generate_random_maze
from .rendering import output_maze
from typing import Optional
import random


class MazeManager:
    def __init__(self, config_file: str) -> None:
        self.config: Config
        self.maze = Maze(200, 200, (0, 0), (199, 199))

    def generate_maze(self, seed: Optional[int] = None) -> int:
        self.maze.reset_grid()
        if seed is None:
            seed = random.randint(-2147483648, 2147483647)
        generate_random_maze(self.maze, seed, True)
        return seed

    def display_maze(self, color_set: int, show_path: bool) -> None:
        if show_path is True:
            self.maze.solve()
        output_maze(self.maze, color_set, show_path)

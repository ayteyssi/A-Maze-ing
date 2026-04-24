from .maze import Maze, Cell
import random


def generate_random_maze(maze: Maze, seed: int, perfect: bool) -> None:
    """
    Contains every functions to generate a maze. And uses them to generate it
    """
    random.seed(seed)

    def is_isolated(cell: Cell) -> bool:
        """
        Tells if a cell is isolated
        (every wall is True and cell not part of 42)
        """
        if (cell.north is True and cell.south is True
                and cell.west is True and cell.east is True
                and not cell.in_42):
            return True
        return False

    def north(x: int, y: int, move: bool) -> tuple[int, int] | None:
        """
        Breaks the wall at the north of the cell, then returns the
        coordinates of the new accessed cell. Returns None if the wall can't
        be destroyed
        """
        if y == 0 or maze.maze[y - 1][x].in_42:
            return None
        if not is_isolated(maze.maze[y - 1][x]) and move is True:
            return None
        maze.maze[y][x].north = False
        maze.maze[y - 1][x].south = False
        return x, y - 1

    def east(x: int, y: int, move: bool) -> tuple[int, int] | None:
        """
        Breaks the wall at the east of the cell, then returns the
        coordinates of the new accessed cell. Returns None if the wall can't
        be destroyed
        """
        if x == len(maze.maze[0]) - 1 or maze.maze[y][x + 1].in_42:
            return None
        if not is_isolated(maze.maze[y][x + 1]) and move is True:
            return None
        maze.maze[y][x].east = False
        maze.maze[y][x + 1].west = False
        return x + 1, y

    def south(x: int, y: int, move: bool) -> tuple[int, int] | None:
        """
        Breaks the wall at the south of the cell, then returns the
        coordinates of the new accessed cell. Returns None if the wall can't
        be destroyed
        """
        if y == len(maze.maze) - 1 or maze.maze[y + 1][x].in_42:
            return None
        if not is_isolated(maze.maze[y + 1][x]) and move is True:
            return None
        maze.maze[y][x].south = False
        maze.maze[y + 1][x].north = False
        return x, y + 1

    def west(x: int, y: int, move: bool) -> tuple[int, int] | None:
        """
        Breaks the wall at the west of the cell, then returns the
        coordinates of the new accessed cell. Returns None if the wall can't
        be destroyed
        """
        if x == 0 or maze.maze[y][x - 1].in_42:
            return None
        if not is_isolated(maze.maze[y][x - 1]) and move is True:
            return None
        maze.maze[y][x].west = False
        maze.maze[y][x - 1].east = False
        return x - 1, y

    def algo_dfs(start_coordinates: tuple[int, int]) -> None:
        """Generates a maze using depth first search algorithm"""
        base_choices = [
                north,
                east,
                south,
                west
            ]
        path_history: list = [start_coordinates]
        choices_history: list = [base_choices.copy()]

        while True:
            while len(choices_history[-1]) == 0:
                choices_history.pop()
                path_history.pop()
                if len(choices_history) == 0:
                    return

            move = choices_history[-1].pop(
                random.randint(0, len(choices_history[-1]) - 1))
            next_cell = move(*(path_history[-1]), True)

            if next_cell is not None:
                path_history.append(next_cell)
                choices_history.append(base_choices.copy())

    def break_random_walls() -> None:
        """
        Breaks random walls in the maze, creating betwin 0 and 6 new
        path to exit on average
        """
        probability = max([5, int(len(maze.maze[0]) * 1
                                  / (100 / len(maze.maze[0])))])
        for y, line in enumerate(maze.maze):
            for x, cell in enumerate(line):
                if y % 3 != 0 or cell.in_42 or x % 3:
                    continue
                if 1 == random.randint(1, probability):
                    move = random.choice([north, east, south, west])
                    move(x, y, False)

    while True:
        random_x = random.randint(0, len(maze.maze[0]) - 1)
        random_y = random.randint(0, len(maze.maze) - 1)
        if maze.maze[random_y][random_x].in_42 is False:
            break
    algo_dfs((random_x, random_y))
    if not perfect:
        break_random_walls()

from .maze import Maze, Cell
import random


def generate_random_maze(maze: Maze, seed: int) -> None:

    def is_isolated(cell: Cell) -> bool:
        if (cell.north is True and cell.south is True
                and cell.west is True and cell.east is True
                and not cell.in_42):
            return True
        return False

    def is_maze_finished(maze: Maze) -> bool:
        for line in maze.maze:
            for cell in line:
                if is_isolated(cell):
                    return False
        return True

    def move_north(x: int, y: int) -> tuple[int, int] | None:
        if (y == 0
                or maze.maze[y - 1][x].in_42
                or not is_isolated(maze.maze[y - 1][x])):
            return None
        maze.maze[y][x].north = False
        maze.maze[y - 1][x].south = False
        return x, y - 1

    def move_east(x: int, y: int) -> tuple[int, int] | None:
        if (x == len(maze.maze[0]) - 1
                or maze.maze[y][x + 1].in_42
                or not is_isolated(maze.maze[y][x + 1])):
            return None
        maze.maze[y][x].east = False
        maze.maze[y][x + 1].west = False
        return x + 1, y

    def move_south(x: int, y: int) -> tuple[int, int] | None:
        if (y == len(maze.maze) - 1
                or maze.maze[y + 1][x].in_42
                or not is_isolated(maze.maze[y + 1][x])):
            return None
        maze.maze[y][x].south = False
        maze.maze[y + 1][x].north = False
        return x, y + 1

    def move_west(x: int, y: int) -> tuple[int, int] | None:
        if (x == 0
                or maze.maze[y][x - 1].in_42
                or not is_isolated(maze.maze[y][x - 1])):
            return None
        maze.maze[y][x].west = False
        maze.maze[y][x - 1].east = False
        return x - 1, y

    def algo_dfs(start_coordinates: tuple[int, int]) -> None:
        base_choices = [
                move_north,
                move_east,
                move_south,
                move_west
            ]
        path_history: list = [start_coordinates]
        choices_history: list = [base_choices.copy()]

        while not is_maze_finished(maze):
            while len(choices_history[-1]) == 0:
                choices_history.pop()
                path_history.pop()

            move = choices_history[-1].pop(
                random.randint(0, len(choices_history[-1]) - 1))
            next_cell = move(*(path_history[-1]))

            if next_cell is not None:
                path_history.append(next_cell)
                choices_history.append(base_choices.copy())

    random.seed(seed)
    random_x = random.randint(0, len(maze.maze[0]) - 1)
    random_y = random.randint(0, len(maze.maze) - 1)
    algo_dfs((random_x, random_y))

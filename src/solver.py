from .maze import Maze


def maze_solver(maze: Maze) -> str:
    """Searches for the best solution in the maze structure using DFS"""
    base_choices = [
                "N",
                "E",
                "S",
                "W"
    ]
    path_history: list = [maze.entry]
    set_history: set = {maze.entry}
    choices_history: list = [base_choices.copy()]
    current_path: list = []
    shortest_path: list = []
    x, y = path_history[-1]

    def move_backwards() -> None:
        nonlocal x, y
        choices_history.pop()
        coordinates = path_history.pop()
        set_history.remove(coordinates)
        current_path.pop()
        x, y = path_history[-1]

    while True:
        while len(choices_history[-1]) == 0:
            if len(choices_history[-1]) == 0 and (x, y) == maze.entry:
                return "".join(shortest_path)
            move_backwards()

        if (x, y) == maze.exit:
            if (len(current_path) < len(shortest_path)
                    or len(shortest_path) == 0):
                shortest_path = current_path.copy()
            move_backwards()
            continue
        move = choices_history[-1].pop(0)

        match move:
            case "N":
                if maze.maze[y][x].north is False:
                    if (x, y - 1) not in set_history:
                        current_path.append(move)
                        y -= 1
            case "E":
                if maze.maze[y][x].east is False:
                    if (x + 1, y) not in set_history:
                        current_path.append(move)
                        x += 1
            case "S":
                if maze.maze[y][x].south is False:
                    if (x, y + 1) not in set_history:
                        current_path.append(move)
                        y += 1
            case "W":
                if maze.maze[y][x].west is False:
                    if (x - 1, y) not in set_history:
                        current_path.append(move)
                        x -= 1

        if (x, y) == path_history[-1]:
            continue
        else:
            path_history.append((x, y))
            set_history.add((x, y))
            choices_history.append(base_choices.copy())

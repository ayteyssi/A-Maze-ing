from .maze import Maze
from sys import stdout
write = stdout.write


class Colors:
    """A class stocking string values to print colored spaces"""
    BLACK = "\033[48;5;0m"
    WHITE = "\033[107m"
    BROWN = "\033[48;5;52m"
    ORANGE = "\033[48;5;166m"
    LIGHT_ORANGE = "\033[48;5;214m"
    YELLOW = "\033[48;5;220m"
    MAROON = "\033[48;5;88m"
    BLUE = "\033[48;5;26m"
    BLUE_21 = "\033[48;5;21m"
    DARK_BLUE = "\033[48;5;19m"
    VERY_DARK_BLUE = "\033[48;5;18m"
    DUCK = "\033[48;5;24m"
    GREEN = "\033[42m"
    RED = "\033[41m"
    CYAN = "\033[106m"
    END = "\033[0m"


COLORSETS = [
    {
        "wall": Colors.WHITE,
        "cell": Colors.BLACK,
        "42": Colors.CYAN,
        "path": Colors.BLUE,
        "2nd_path": Colors.VERY_DARK_BLUE
    },
    {
        "wall": Colors.BROWN,
        "cell": Colors.ORANGE,
        "42": Colors.MAROON,
        "path": Colors.YELLOW,
        "2nd_path": Colors.LIGHT_ORANGE
    },
    {
        "wall": Colors.BLUE,
        "cell": Colors.CYAN,
        "42": Colors.DARK_BLUE,
        "path": Colors.VERY_DARK_BLUE,
        "2nd_path": Colors.BLUE_21
    }
]


def output_maze(maze: Maze, color_set: int, show_path: bool) -> None:
    """
    A function that prints the maze's structure in a convenient way
    in the terminal
    """
    color_set = color_set % 3
    wall_color = COLORSETS[color_set]["wall"]
    cell_color = COLORSETS[color_set]["cell"]
    color_42 = COLORSETS[color_set]["42"]
    path_color = COLORSETS[color_set]["path"]
    path_color_2 = COLORSETS[color_set]["2nd_path"]
    out = ""

    for y, line in enumerate(maze.maze):
        for x, cell in enumerate(line):
            out += f"{wall_color}  {Colors.END}"
            if maze.maze[y - 1][x].in_42 and cell.in_42:
                out += f"{color_42}  {Colors.END}"
            elif cell.north is True:
                out += f"{wall_color}  {Colors.END}"
            elif maze.maze[y - 1][x].in_path and cell.in_path and show_path:
                out += f"{path_color_2}  {Colors.END}"
            else:
                out += f"{cell_color}  {Colors.END}"
        out += f"{wall_color}  {Colors.END}\n"

        for x, cell in enumerate(line):
            if maze.maze[y][x - 1].in_42 and cell.in_42:
                out += f"{color_42}  {Colors.END}"
            elif cell.west is True:
                out += f"{wall_color}  {Colors.END}"
            elif maze.maze[y][x - 1].in_path and cell.in_path and show_path:
                out += f"{path_color_2}  {Colors.END}"
            else:
                out += f"{cell_color}  {Colors.END}"

            if y == maze.entry[1] and x == maze.entry[0]:
                out += f"{Colors.GREEN}  {Colors.END}"
            elif y == maze.exit[1] and x == maze.exit[0]:
                out += f"{Colors.RED}  {Colors.END}"
            elif cell.in_42:
                out += f"{color_42}  {Colors.END}"
            elif cell.in_path and show_path is True:
                out += f"{path_color}  {Colors.END}"
            else:
                out += f"{cell_color}  {Colors.END}"
        out += f"{wall_color}  {Colors.END}\n"

    out += (f"{wall_color}  {Colors.END}" * (len(maze.maze[0]) * 2 + 1))
    out += '\n'
    write(out)

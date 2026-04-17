from .maze import Maze


class Colors:
    """A class stocking string values to print colored spaces"""
    BLACK = "\033[0;0;0m"
    WHITE = "\033[107m"
    GREEN = "\033[42m"
    RED = "\033[41m"
    CYAN = "\033[106m"
    END = "\033[0m"


COLORSETS = [
    {"wall": Colors.WHITE, "cell": Colors.BLACK}
]


def output_maze(maze: Maze, color_set: int, show_path: bool) -> None:
    wall_color = COLORSETS[color_set]["wall"]
    cell_color = COLORSETS[color_set]["cell"]

    for y, line in enumerate(maze.maze):
        for x, cell in enumerate(line):
            print(f"{wall_color}  {Colors.END}", end="")
            if maze.maze[y - 1][x].in_42 and cell.in_42:
                print(f"{Colors.CYAN}  {Colors.END}", end="")
            elif cell.north is True:
                print(f"{wall_color}  {Colors.END}", end="")
            else:
                print(f"{cell_color}  {Colors.END}", end="")
        print(f"{wall_color}  {Colors.END}")

        for x, cell in enumerate(line):
            if maze.maze[y][x - 1].in_42 and cell.in_42:
                print(f"{Colors.CYAN}  {Colors.END}", end="")
            elif cell.west is True:
                print(f"{wall_color}  {Colors.END}", end="")
            else:
                print(f"{cell_color}  {Colors.END}", end="")

            if y == maze.entry[1] and x == maze.entry[0]:
                print(f"{Colors.GREEN}  {Colors.END}", end="")
            elif y == maze.exit[1] and x == maze.exit[0]:
                print(f"{Colors.RED}  {Colors.END}", end="")
            elif cell.in_42 is True:
                print(f"{Colors.CYAN}  {Colors.END}", end="")
            else:
                print(f"{cell_color}  {Colors.END}", end="")
        print(f"{wall_color}  {Colors.END}")

    print(f"{wall_color}  {Colors.END}" * (len(maze.maze[0]) * 2 + 1))

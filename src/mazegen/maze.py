class Maze:
    """A class that contains the maze's structure"""
    def __init__(self,
                 width: int,
                 height: int,
                 entry: tuple[int, int],
                 exit: tuple[int, int]) -> None:
        self.entry = entry
        self.exit = exit
        self.init_grid(width, height)

    def init_grid(self, width: int, height: int) -> None:
        """Initiates the base maze structure full of isolated cells"""
        self.maze: list[list[Cell]] = list()
        for _ in range(height):
            self.maze.append(list())
            for _ in range(width):
                self.maze[-1].append(Cell())

        if width < 10 or height < 10:
            return

        def draw_42() -> None:
            """Adds '42' cells in the middle of the maze"""
            mid = (width // 2 - 1, height // 2 - 1)
            self.maze[mid[1] - 1][mid[0] - 1].in_42 = True
            self.maze[mid[1]][mid[0] - 1].in_42 = True
            self.maze[mid[1] + 1][mid[0] - 1].in_42 = True
            self.maze[mid[1] + 2][mid[0] - 1].in_42 = True
            self.maze[mid[1]][mid[0] - 2].in_42 = True
            self.maze[mid[1]][mid[0] - 3].in_42 = True
            self.maze[mid[1] - 1][mid[0] - 3].in_42 = True
            self.maze[mid[1] - 2][mid[0] - 3].in_42 = True
            self.maze[mid[1]][mid[0] + 1].in_42 = True
            self.maze[mid[1] - 2][mid[0] + 1].in_42 = True
            self.maze[mid[1] + 1][mid[0] + 1].in_42 = True
            self.maze[mid[1] + 2][mid[0] + 1].in_42 = True
            self.maze[mid[1]][mid[0] + 2].in_42 = True
            self.maze[mid[1] - 2][mid[0] + 2].in_42 = True
            self.maze[mid[1] + 2][mid[0] + 2].in_42 = True
            self.maze[mid[1] - 2][mid[0] + 3].in_42 = True
            self.maze[mid[1] - 1][mid[0] + 3].in_42 = True
            self.maze[mid[1]][mid[0] + 3].in_42 = True
            self.maze[mid[1] + 2][mid[0] + 3].in_42 = True

        draw_42()
        if self.maze[self.entry[1]][self.entry[0]].in_42:
            raise ValueError("Invalid entry - entry is part of 42")
        if self.maze[self.exit[1]][self.exit[0]].in_42:
            raise ValueError("Invalid exit - exit is part of 42")

    def reset_grid(self) -> None:
        """Puts every wall of every cell to 'True'"""
        for line in self.maze:
            for cell in line:
                cell.north = True
                cell.east = True
                cell.south = True
                cell.west = True
                cell.in_path = False

    def formatted_maze(self) -> str:
        """Returns the maze structure into the subject's requested format"""
        def cell_value(cell: Cell) -> str:
            """
            Calculates the 'value' of a cell in accordance to the subject's
            requested format
            """
            int_value = (
                cell.north
                + cell.east * 2
                + cell.south * 4
                + cell.west * 8
            )
            return "0123456789ABCDEF"[int_value]

        result = ""
        for line in self.maze:
            for cell in line:
                result += cell_value(cell)
            result += '\n'

        result += '\n'
        result += f"{self.entry[0]},{self.entry[1]}"
        result += '\n'
        result += f"{self.exit[0]},{self.exit[1]}"
        result += '\n'
        result += self.path
        return result

    def solve(self) -> None:
        """Finds a solution for the maze and stocks it in the path variable"""
        from .solver import maze_solver
        self.path = maze_solver(self)
        x, y = self.entry
        for move in self.path:
            match move:
                case "N":
                    y -= 1
                    self.maze[y][x].in_path = True
                case "E":
                    x += 1
                    self.maze[y][x].in_path = True
                case "S":
                    y += 1
                    self.maze[y][x].in_path = True
                case "W":
                    x -= 1
                    self.maze[y][x].in_path = True
        self.maze[self.entry[1]][self.entry[0]].in_path = True
        self.maze[self.exit[1]][self.exit[0]].in_path = True


class Cell:
    """A class for cells in the maze"""
    def __init__(self) -> None:
        self.north = True
        self.east = True
        self.south = True
        self.west = True
        self.in_42 = False
        self.in_path = False

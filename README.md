*This project has been created as part of the 42 curriculum by drafin, ayteyssi.*

# Description
A-Maze-ing is a Python project that generates, displays, and solves customizable mazes. The goal is to provide a flexible tool for maze generation and visualization, with a focus on code reusability and clear structure. The project supports configuration via a text file and offers both perfect and imperfect maze generation.

# Instructions

## Installation
- Install dependencies with:
  ```sh
  make install
  ```

## Usage
- To run the program:
  ```sh
  make run
  ```
- To lint the code:
  ```sh
  make lint
  ```
- To debug:
  ```sh
  make debug
  ```

# Config File Structure
The configuration file (e.g., `config.txt`) must contain:
```
WIDTH=30
HEIGHT=30
ENTRY=0,0
EXIT=29,29
OUTPUT_FILE=output_maze.txt
PERFECT=no
```
- `WIDTH`, `HEIGHT`: Maze dimensions (integers > 0)
- `ENTRY`, `EXIT`: Entry/exit coordinates (x,y)
- `OUTPUT_FILE`: Output file name (must end with `.txt`)
- `PERFECT`: `yes`/`no` (perfect maze = one solution)

# Maze Generation Algorithm
We use a randomized Depth-First Search (DFS) algorithm to generate the maze. For imperfect mazes, random walls are broken after the initial generation to create multiple solutions.

## Why this algorithm?
DFS is simple, efficient, and guarantees a perfect maze (one solution) when used alone. It is easy to adapt for imperfect mazes by breaking additional walls.

# Reusable Code
- The `Maze`, `MazeManager`, and `MazeConfig` classes are modular and can be reused for other maze-related projects.
- The maze generation and solving algorithms are separated for easy extension or replacement.
- Rendering is decoupled from logic, allowing for different display options.

# Team & Project Management
- **drafin**: configuration parsing, readme.
- **ayteyssi**: Rendering, documentation and maze generation.
- Both: solving algorithm.

## Planning & Evolution
- Initial planning focused on modularity and testability.
- The project evolved to add color themes and imperfect maze support.
- Collaboration was managed via Git and regular code reviews.

## What worked well
- Clear separation of concerns.
- Use of Pydantic for robust config validation.
- Flexible rendering and CLI interface.

## What could be improved
- More advanced maze algorithms could be added.
- Additional display options (e.g., GUI, export formats).
- More automated tests.

## Tools Used
- Pydantic
- Makefile for automation
- `uv` for dependency management
- Git for version control

# Resources
- [Wikipedia: Maze generation algorithm](https://en.wikipedia.org/wiki/Maze_generation_algorithm)

- [DFS Algorithm](https://en.wikipedia.org/wiki/Depth-first_search)

- [Wikipedia: Maze solving algorithm](https://en.wikipedia.org/wiki/Maze_solving_algorithm)

## Use of AI
AI (GitHub Copilot) was used for:
- Readme.
- learning new concepts.

# Advanced Features
- Multiple color themes for maze display
- Option to generate perfect or imperfect mazes
- Robust config validation with Pydantic

---
*For more details, see the source code and comments in each module.*

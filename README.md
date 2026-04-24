*This project has been created as part of the 42 curriculum by drafin, ayteyssi.*

# Description
A-Maze-ing is a Python project that generates, solves and displays customizable mazes. The goal is to provide a flexible tool for maze generation and visualization, with a focus on code reusability and clear structure. The project supports configuration via a text file and offers both perfect and imperfect maze generation. The generated maze should also contain fully closed cells in the middle, wich will write 42 when visualy represented.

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
- To build a package installable with pip based on the reusable `MazeManager` class:
  ```sh
  make build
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
The configuration file (e.g., `config.txt`) must contain this keys and finish with ".txt":
```
WIDTH
HEIGHT
ENTRY
EXIT
OUTPUT_FILE
PERFECT
```
Keys must be attributed to their values using this format: `KEY=value` (e.g: `WIDTH=20`).
- `WIDTH`, `HEIGHT`: Maze dimensions (integers > 0)
- `ENTRY`, `EXIT`: Entry/exit coordinates (x,y)
- `OUTPUT_FILE`: Output file name (must end with `.txt`)
- `PERFECT`: `yes`/`no` (perfect maze = one solution)

# Maze Generation Algorithm
We used a randomized Depth-First Search (DFS) algorithm to generate the maze. Our DFS is iteratively implemented based on the documentation of the recursive and iterative DFS for generating mazes on Wikipedia. The principle is simple: Start at a random point in an initial grid full of fully closed cells (with walls on every direction). Then break a random wall if possible and go on the new available cell. 

It is not possible to go on a cell if it has already been visited, if it's out of the maze, or if it's part of the "42" writen in the middle of the maze.

Then when the generation can't go anywhere on a new cell, it just goes backward and create another branch on a previously visited cell, creating this maze shape.

For imperfect mazes, random walls are broken after the initial generation to, in most cases, create multiple solutions.

## Why this algorithm?
DFS is simple, efficient, and guarantees a perfect maze (one solution) when used alone. It is simple to adapt for this project.

## Maze Solver Algorithm
The solver is also a DFS but not randomised. It only means that it will not randomly choose the direction where it goes, wich isn't a problem because the whole maze will be traveled anyway. The algorithm searches for every solution and only keeps the better one as asked in the subject. 

# Reusable Code
The `make build` creates a `mazegen-*.tar.gz` file that can be installed by doing this command in your python environement: 
```bash
pip install mazegen-*.tar.gz
```
Then the `MazeManager` class can be imported like follows:
```python
from mazegen import MazeManager
```
The `MazeManager` class can do simple operations on a maze:

- Create the base structure of cells with `__init__()`.
- Generate a random maze using DFS algorithm, solve it, and output
the result in a file with `generate_maze()`.
- Display the maze in a convinient way in the terminal with
`display_maze()`.

The 'real' maze's structure is a list of list of `Cell` which
can be access at `MazeManager.maze.maze`. Each cell have a boolean variable for
each wall (e.g: `cell.north` for the northen wall, ect...), a boolean to
know if the cell is part of the 42 printed in the middle (`cell.in_42`)
and a boolean to know if it's in the path when a maze is generated
(`cell.in_path`).

# Team & Project Management
- **drafin**: configuration parsing, readme.
- **ayteyssi**: Rendering, documentation and maze generation.
- Both: solving algorithm, debugging.

## Planning & Evolution
- Every member of the group needed to code at least a main part of the project, separation of project parts has been decided in relation to the time that each member could invest in the project.
- A simple A-Maze-ing with simple functionnalities (e.g: rendering the maze using the terminal and not using the MiniLibX)

## What worked well
- Clear separation of concerns and good distribution of time consuming tasks.
- Use of Pydantic for robust config validation.
- Flexible rendering and CLI interface.

## What could be improved
- More different maze algorithms could be added.
- Additional display options (e.g., GUI, export formats).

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
AI was used for:
- Readme.
- learning new concepts.

# Advanced Features
- Multiple color themes for maze display
- Option to generate perfect or imperfect mazes
- Robust config validation with Pydantic
- Option to choose a seed when re-generating a maze

install:
	uv sync

run:
	uv run a_maze_ing.py config.txt

build:
	...

debug:
	uv run python -m pdb a_maze_ing.py

clean:
	rm -rf */__pycache__ */.mypy_cache .mypy_cache __pycache__

lint:
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
	flake8 .

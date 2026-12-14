check_uv:
	@command -v uv >/dev/null 2>&1 || { \
		echo "Error: uv is not installed."; \
		echo "Install it with: pip install uv"; \
		exit 1; \
	}

install: check_uv
	uv sync

run: check_uv
	uv run a_maze_ing.py config.txt

build: check_uv
	uv build
	mv dist/mazegen-1.0.0.tar.gz .
	rm -rf src/mazegen.egg-info/ dist/

debug: check_uv
	uv run python -m pdb a_maze_ing.py

clean:
	find . -type d -name "__pycache__" -not -path "./.venv/*" -prune -exec rm -rf {} +
	rm -rf .mypy_cache .pytest_cache

lint:
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
	flake8 .

.PHONY: install run lint clean

UV := uv

install:
	$(UV) sync

run:
	$(UV) run python -m src

lint:
	$(UV) run flake8 src
	$(UV) run mypy src --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

clean:
	rm -rf .venv .mypy_cache .ruff_cache .pytest_cache __pycache__ src/__pycache__

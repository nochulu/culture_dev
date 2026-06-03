VENV   = .venv
PYTHON = $(VENV)/bin/python
PIP    = $(VENV)/bin/pip

.PHONY: create-structure venv install-dep install install-build \
        test-pytest test typecheck lint format check build publish-test clean

create-structure:
	mkdir -p src docs tests
	touch docs/DOMAIN.md
	touch src/.gitkeep
	touch tests/.gitkeep
	touch .gitignore
	touch requirements.txt
	touch setup.py
	touch README.md

venv:
	python -m venv $(VENV)

install-dep: venv
	$(PIP) install -r requirements.txt

install: install-dep
	$(PIP) install -e .

install-build: venv
	$(PIP) install build twine

test-pytest:
	$(PYTHON) -m pytest tests/ -v

test: install test-pytest

typecheck:
	$(VENV)/bin/mypy src/

lint:
	$(VENV)/bin/ruff check src/

format:
	$(VENV)/bin/ruff format src/

check: typecheck lint

build: install-build
	$(PYTHON) -m build

publish-test: build
	$(PYTHON) -m twine upload --repository testpypi dist/*

clean:
	rm -rf dist/ build/ src/*.egg-info .venv/ .pytest_cache/ __pycache__/

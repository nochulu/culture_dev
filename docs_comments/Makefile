VENV   = .venv
PYTHON = $(VENV)/bin/python
PIP    = $(VENV)/bin/pip

.PHONY: create-structure venv install-dep install test-pytest test docs clean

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

test-pytest:
	$(PYTHON) -m pytest tests/ -v

test: install test-pytest

docs: install-dep
	$(VENV)/bin/sphinx-build -b html docs/source docs/build/html

clean:
	rm -rf .venv/ dist/ build/ src/*.egg-info .pytest_cache/ docs/build/

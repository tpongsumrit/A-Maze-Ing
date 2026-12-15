PYTHON = python3
VENV = .venv
VENV_BIN = $(VENV)/bin
PIP = $(VENV_BIN)/pip
VENV_PYTHON = $(VENV_BIN)/python
REQUIREMENT = requirement.txt

MAIN = a_maze_ing.py
CONFIG = config.txt

MYPY_FLAGS	= --warn-return-any --warn-unused-ignores --ignore-missing-imports \
			  --disallow-untyped-defs --check-untyped-defs

.PHONY: all install run debug clean lint lint-strict

all: run

install:
	$(PYTHON) -m venv $(VENV)
	$(PIP) install -r $(REQUIREMENT) 

run:
	$(VENV_PYTHON) $(MAIN) $(CONFIG)

debug:
	$(VENV_PYTHON) -m pdb $(MAIN) $(CONFIG)

clean:
	rm -rf .mypy_cache .pytest_cache
# 	prune คือให้เจอแล้วหยุดไม่ต้องไปข้างในต่อ ส่วน {} + คือให้มารวมไว้แล้วลบทีเดียว
	find . -type d -name __pycache__ -prune -exec rm -rf {} +

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores\
	 --ignore-missing-imports --disallow-untyped-defs\
	 --check-untyped-defs

lint-strict:
	flake8 .
	mypy . --strict

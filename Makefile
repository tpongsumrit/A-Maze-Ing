PYTHON = python3
VENV = .venv
VENV_BIN = $(VENV)/bin
PIP = $(VENV_BIN)/pip
REQUIREMENT = requirement.txt

MAIN = main.py
CONFIG = config.txt

MYPY_FLAGS	= --warn-return-any --warn-unused-ignores --ignore-missing-imports \
			  --disallow-untyped-defs --check-untyped-defs

.PHONY: all install run debug clean lint lint-strict

all: run

install:
	$(PYTHON) -m venv $(VENV)
	$(PIP) install flake8 mypy $(REQUIREMENT)

run:
	$(PYTHON) $(MAIN) $(CONFIG)

debug:
	$(PYTHON) -m pdb $(MAIN) $(CONFIG)

clean:

lint:

lint-strict:

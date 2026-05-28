.PHONY: help install dev build exe clean run

help:
	@echo "PyQt6 Contact Manager"
	@echo "make install  - Install dependencies"
	@echo "make dev      - Install in dev mode"
	@echo "make build    - Build distribution"
	@echo "make exe      - Build executable"
	@echo "make run      - Run application"

install:
	pip install -r requirements.txt

dev:
	pip install -e .

build:
	pip install build
	python -m build

exe:
	pip install PyInstaller
	python build_executable.py

run:
	python main.py

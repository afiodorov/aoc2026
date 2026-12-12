.PHONY: format check

format:
	ruff check --select I --fix .
	ruff format .

check:
	.venv/bin/python check.py

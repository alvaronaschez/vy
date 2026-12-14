run:
	python main.py
activate:
	. .venv/bin/activate
debug:
	python -m pdb -p $(pgrep python)
format:
	isort piece_table.py
	black piece_table.py
typing:
	pyright piece_table.py
lint:
	flake8 piece_table.py
check: format lint typing
cloc:
	cloc piece_table.py
doctest:
	python -m doctest main2.py

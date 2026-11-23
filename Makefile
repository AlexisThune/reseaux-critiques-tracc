.PHONY: setup data analysis figures all lint test

setup:      ## Installer l'environnement
	uv sync
data:       ## Télécharger et préparer les données
	uv run convergence data
analysis:   ## Calculer l'exposition par hexagone
	uv run convergence analysis
figures:    ## Produire cartes, animation et carte interactive
	uv run convergence figures
all: data analysis figures
lint:
	uv run ruff check . && uv run ruff format --check .
test:
	uv run pytest -q

BLUE = \033[1;34m
GREEN = \033[1;32m
RESET = \033[0m
NAME = Pac-Man
PYTHON = uv run python
CONFIG = config.json

.PHONY: install run debug clean lint lint-strict

install:
	@printf '$(BLUE)Installation des dépendances...$(RESET)\n'
	uv sync

run:
	@printf '$(BLUE)Lancement de PAC-MAN$(RESET)\n'
	$(PYTHON) pac-man.py $(CONFIG)

debug:
	$(PYTHON) -m pdb pac-man.py $(CONFIG)

clean:
	@printf '$(BLUE)Nettoyage des fichiers...$(RESET)\n'
	rm -rf .mypy_cache
	find . -type d -name "__pycache__" -exec rm -rf {} +

fclean: clean
	@printf '$(BLUE)Reinitialisation...$(RESET)\n'
	rm -rf uv.lock
	rm -rf .venv
	rm -rf src/setting/highscores.json

lint:
	@printf '$(BLUE)Lancement de flake8...$(RESET)\n'
	- uv run flake8 .
	@printf '$(BLUE)Lancement de mypy...$(RESET)\n'
	- uv run mypy --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs .
	@printf '$(GREEN)MYPY et Flake8 terminés.$(RESET)\n'

lint-strict:
	@printf '$(BLUE)Lancement de flake8...$(RESET)\n'
	- uv run flake8 .
	@printf '$(BLUE)Lancement de mypy (mode strict)...$(RESET)\n'
	- uv run mypy --strict .
	@printf '$(GREEN)MYPY et Flake8 terminés en mode STRICT.$(RESET)\n'
*This project has been created as part of the 42 curriculum by `fdedieu` and `gematura`.*

**🇫🇷 [Version Française](README_fr.md)**

# 🕹️ Pac-Man - 42 Project

## Description
This project consists of recreating the famous Pac-Man arcade game in Python (>= 3.10), following a modular and object-oriented architecture. The project features a smooth graphical interface, the integration of an external level generator, a robust configuration system, high score saving, as well as advanced artificial intelligence to reproduce the original behaviors of the ghosts.

## Instructions
The project comes with a `Makefile` to automate the main tasks, including the use of the virtual package manager (`uv`).

**1. Installing dependencies:**
```bash
make install
```
*(This command creates the virtual environment and installs the required libraries such as `pygame`, `pydantic`, and the external module `mazegenerator`).*

**2. Running the game:**
```bash
make run
```
You can also launch the game manually by passing the configuration file as an argument:
```bash
python3 pac-man.py config.json
```

**3. Debugging and Linting:**
- Launch debug mode (pdb): `make debug`
- Run static code analysis (Flake8 & MyPy): `make lint` or `make lint-strict`
- Clean cache: `make clean`

## Configuration
The game is configurable via a `config.json` file. This file supports comments (lines starting with `#` or `//`), which are filtered out during loading. 
In case of a missing or invalid value, the game automatically falls back to default values to prevent any crashes.

**Suggested default values:**
- `lives`: 3 (Number of lives)
- `points_per_pacgum`: 10 (Points per classic pac-dot)
- `points_per_super_pacgum`: 50 (Points per power pellet)
- `points_per_ghost`: 200 (Points for eating a ghost)
- `level_max_time`: 90 (Maximum time per level in seconds)
- `invincibility`: false (Cheat option)
- `next_level`: false (Cheat option)
- `infinite_time`: false (Cheat option)

## Highscore
The Highscore system is designed to be persistent and robust. 
- Data is saved in the JSON file `src/setting/highscores.json`. 
- We used `Pydantic` to validate player inputs (the name is limited to 10 alphanumeric characters, and scores cannot be negative).
- The top 10 scores are displayed in the main menu, and the player can enter their name at the end of a game (victory or defeat).

## Maze Generation
The maze is generated dynamically using the external package **A-Maze-ing**, assigned by another group.
- The `PERFECT` parameter of this generator is set to `False` to create looped corridors compatible with Pac-Man's mechanics.
- The first level uses a fixed `seed` (e.g., 42) to guarantee an identical layout during the first phase of the game, then subsequent levels (up to 10) use random seeds generating new layouts of increasing difficulty.

## Implementation
- **Language & Standards:** Code written in Python 3.10+ with strict typing validated by `mypy` and formatted according to `flake8`.
- **Fault Tolerance:** All potential exceptions (missing files, JSON parsing errors) are encapsulated in `try-except` blocks. The program generates no tracebacks during use.
- **Cheat Mode:** A cheat menu is accessible from the Pause menu, allowing activation of invincibility, freezing the timer, or skipping directly to the next level, thus facilitating evaluation (peer-review).

## General Software Architecture
The software architecture relies on a clear separation of responsibilities:
- **Entry point (`pac-man.py`):** Loads the configuration, the score manager, and launches the menu.
- **Configuration Module (`src.cfg`):** Reads, cleans (comment parser), and validates JSON data via Pydantic models (`JsonValidator`).
- **Display Module (`src.display`):** Contains window classes (Menu, Instructions, Game, End) all inheriting from the base `Window` class. It manages the Pygame rendering.
- **System Module (`src.system`):** Core of the game.
  - `GamePlay` manages the game loop, timers, and collision physics.
  - `Characters` (`PacMan`, `Ghost`) implements movement logic. The ghost AI uses the **BFS** (Breadth-First Search) algorithm to find the optimal path through the maze corridors according to 4 distinct behaviors.
  - `Maze` handles the translation of the external generator's output into a playable and displayable matrix.

## Project Management

The development of the project took place over a period of almost three weeks, from **August 3 to August 21, 2026**, adopting an incremental and asynchronous approach.

The distribution of tasks was defined as follows to maximize efficiency:
- **fdedieu** took charge of the entire user interface design (module `display`) as well as the configuration system and its parser (module `cfg`).
- **gematura** focused on the business logic, AI, and game physics (module `system`), as well as the project infrastructure (`Makefile`).

To ensure smooth continuous integration and resolve any potential conflicts, the team set up **a synchronization and code merging point every Friday**.

Starting Friday, August 14, we switched to an exclusively team-based working phase. This final week was entirely dedicated to the general improvement of the gaming experience, bug fixing (QA), as well as strict code standardization (MyPy typing, Flake8 linting) in order to meet the quality requirements of the final delivery.

### Progress Charts

- 📅 [Timeline](timeline/timeline.md)

## Resources & AI Usage
**Resources:**
- Pygame Documentation: https://www.pygame.org/docs/
- Pydantic Documentation: https://docs.pydantic.dev/
- BFS Algorithm (Pathfinding): Articles and tutorials on breadth-first search.

**AI Usage Declaration:**

AI tools (Large Language Models) were used during this project strictly following the school's guidelines:
* **Task automation**: Writing README files and translating documents.
* **Brainstorming**: Discussion on the theoretical differences between BM25 and semantic search to write an efficient hybrid search function (RRF).
* **Code review**: Using AI as a secondary linting tool to suggest improvements for `flake8` and `mypy` compliance before peer review.
No core logic was blindly copy-pasted; all AI-assisted features have been thoroughly tested, refactored, and are fully understood by the author.

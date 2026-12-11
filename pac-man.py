import sys
from pathlib import Path
import pygame
from src.display import MainMenu
from src.system import Highscores
from src.cfg import Config


pygame.init()


def find_file_in_project(filename: str) -> str:
    """Cherche un fichier dans toute l'arborescence du projet."""
    root_dir = Path(__file__).resolve().parent

    for filepath in root_dir.rglob(filename):
        if filepath.is_file():
            return str(filepath)
    return ""


def main() -> None:
    try:
        if len(sys.argv) < 2:
            raise Exception("No config file specified. "
                            "Usage: python pac-man.py <config_file>")

        if len(sys.argv) > 2:
            raise Exception("Too many arguments. "
                            "Usage: python pac-man.py <config_file>")

        config_file_path = find_file_in_project(sys.argv[1])

        config = Config(config_file_path)

    except Exception as e:
        print(e)
        return

    highscores = Highscores()
    try:
        highscores.load_highscores()
    except Exception as e:
        print(f"ERROR: {e}")

    menu = MainMenu(highscores=highscores, config=config)
    menu.launch()
    pygame.quit()


if __name__ == "__main__":
    main()

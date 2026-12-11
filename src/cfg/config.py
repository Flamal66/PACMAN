import json
from pathlib import Path
from typing import Any
from .parser import load_file


class Config():
    """
    Classe de configuration pour stocker les informations du niveau.

    Gère le chargement et la sauvegarde des paramètres du jeu à partir
    et vers un fichier de configuration structuré.
    """
    def __init__(self, file: str) -> None:
        """
        Initialise la configuration en chargeant les données depuis un fichier.

        Args:
            file (str): Le chemin vers le fichier de configuration.
        """
        self.cfg: dict[str, Any] = load_file(file)

    def save_data(self, save_directory: Path) -> None:
        """
        Sauvegarde les données de configuration actuelles dans un fichier JSON.

        Args:
            save_directory (Path): Le chemin du fichier de destination pour la
                                   sauvegarde.
        """
        with open(save_directory, 'w') as f:
            json.dump(
                self.cfg,
                f,
                indent=4
            )

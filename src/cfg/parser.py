import json
from typing import Any
from pydantic import BaseModel, ValidationError, field_validator
from .errors import ConfigError


class JsonValidator(BaseModel):
    """
    Modèle de validation Pydantic pour les paramètres de configuration.

    Définit les valeurs par défaut et valide les types et contraintes
    des différentes options du jeu (vies, points, temps, options de triche).
    """
    lives: int = 3
    points_per_pacgum: int = 10
    points_per_super_pacgum: int = 50
    points_per_ghost: int = 200
    level_max_time: int = 90
    invincibility: bool = False
    next_level: bool = False
    infinite_time: bool = False

    @field_validator("lives", mode='before')
    @classmethod
    def validate_lives(cls, value: int) -> int:
        """
        Valide le nombre de vies.

        Vérifie que la valeur est un entier strictement positif.
        Sinon, utilise la valeur par défaut (3).

        Args:
            value (int): La valeur lue dans le fichier.

        Returns:
            int: Le nombre de vies validé.
        """
        if not isinstance(value, int) or value <= 0:
            print("Invalid lives: use default value")
            return 3
        else:
            return value

    @field_validator("points_per_pacgum", mode='before')
    @classmethod
    def validate_pts_pacgum(cls, value: int) -> int:
        """
        Valide le nombre de points rapportés par une pac-gomme classique.

        Vérifie que la valeur est un entier strictement positif.
        Sinon, utilise la valeur par défaut (10).

        Args:
            value (int): La valeur lue dans le fichier.

        Returns:
            int: Le nombre de points validé.
        """
        if not isinstance(value, int) or value <= 0:
            print("Invalid points_per_pacgum: use default value")
            return 10
        else:
            return value

    @field_validator("points_per_super_pacgum", mode='before')
    @classmethod
    def validate_pts_super_pacgum(cls, value: int) -> int:
        """
        Valide le nombre de points rapportés par une super pac-gomme.

        Vérifie que la valeur est un entier strictement positif.
        Sinon, utilise la valeur par défaut (50).

        Args:
            value (int): La valeur lue dans le fichier.

        Returns:
            int: Le nombre de points validé.
        """
        if not isinstance(value, int) or value <= 0:
            print("Invalid points_per_super_pacgum: use default value")
            return 50
        else:
            return value

    @field_validator("points_per_ghost", mode='before')
    @classmethod
    def validate_pts_ghost(cls, value: int) -> int:
        """
        Valide le nombre de points rapportés en mangeant un fantôme.

        Vérifie que la valeur est un entier strictement positif.
        Sinon, utilise la valeur par défaut (200).

        Args:
            value (int): La valeur lue dans le fichier.

        Returns:
            int: Le nombre de points validé.
        """
        if not isinstance(value, int) or value <= 0:
            print("Invalid points_per_ghost: use default value")
            return 200
        else:
            return value

    @field_validator("level_max_time", mode='before')
    @classmethod
    def validate_lvl_max_time(cls, value: int) -> int:
        """
        Valide le temps maximum alloué par niveau.

        Vérifie que la valeur est un entier supérieur ou égal à 60.
        Sinon, utilise la valeur par défaut (90).

        Args:
            value (int): La valeur lue dans le fichier.

        Returns:
            int: Le temps validé en secondes.
        """
        if not isinstance(value, int) or value < 60:
            print("Invalid level_max_time: use default value")
            return 90
        else:
            return value

    @field_validator("invincibility", mode='before')
    @classmethod
    def validate_invincibility(cls, value: int) -> bool:
        """
        Valide l'activation du mode invincibilité.

        Vérifie que la valeur est un booléen.
        Sinon, utilise la valeur par défaut (False).

        Args:
            value (int): La valeur lue dans le fichier.

        Returns:
            bool: L'état d'activation validé.
        """
        if not isinstance(value, bool):
            print("Invalid invincibility: use default value")
            return False
        else:
            return value

    @field_validator("next_level", mode='before')
    @classmethod
    def validate_next_lvl(cls, value: int) -> bool:
        """
        Valide l'activation de l'option pour passer au niveau suivant.

        Vérifie que la valeur est un booléen.
        Sinon, utilise la valeur par défaut (False).

        Args:
            value (int): La valeur lue dans le fichier.

        Returns:
            bool: L'état d'activation validé.
        """
        if not isinstance(value, bool):
            print("Invalid next_level: use default value")
            return False
        else:
            return value

    @field_validator("infinite_time", mode='before')
    @classmethod
    def validate_infinite_time(cls, value: int) -> bool:
        """
        Valide l'activation du mode temps infini.

        Vérifie que la valeur est un booléen.
        Sinon, utilise la valeur par défaut (False).

        Args:
            value (int): La valeur lue dans le fichier.

        Returns:
            bool: L'état d'activation validé.
        """
        if not isinstance(value, bool):
            print("Invalid infinite_time: use default value")
            return False
        else:
            return value


def clear_json(file: Any) -> dict[str, Any]:
    """
    Nettoie un fichier JSON en ignorant les lignes de commentaires.

    Permet d'utiliser des commentaires (lignes commençant par '#' ou '//')
    dans un fichier JSON en les filtrant avant le décodage.

    Args:
        file (Any): Le chemin vers le fichier JSON à nettoyer.

    Returns:
        dict[str, Any]: Les données JSON sous forme de dictionnaire une fois
                        les commentaires retirés.
    """
    clean_lines = []
    with open(file, 'r') as f:
        for line in f.readlines():
            if line.strip().startswith("#"):
                continue
            elif line.strip().startswith("//"):
                continue
            else:
                clean_lines.append(line)

    clean_content = "".join(clean_lines)
    if not clean_content:
        data = {}
    else:
        data = json.loads(clean_content)

    return data


def load_file(file: Any) -> dict[str, Any]:
    """
    Charge, nettoie et valide le fichier de configuration JSON.

    Traite le fichier pour retirer les commentaires, tente un décodage JSON,
    puis utilise JsonValidator pour garantir l'intégrité des données lues.

    Args:
        file (Any): Le chemin vers le fichier de configuration.

    Returns:
        dict[str, Any]: Un dictionnaire contenant la configuration validée.

    Raises:
        ConfigError: Si le fichier est introuvable, mal formaté ou ne passe
                     pas la validation.
    """
    try:
        data = clear_json(file)

    except FileNotFoundError:
        raise ConfigError("Input file not found")

    except json.JSONDecodeError as e:
        raise ConfigError(f"Invalid Json format: {e}")

    try:
        config = JsonValidator.model_validate(data)
        return config.model_dump()

    except ValidationError as e:
        raise ConfigError(f" Validation Error: {e}")

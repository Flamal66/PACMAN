import json
from pathlib import Path
from pydantic import BaseModel, Field


class HighscoresData(BaseModel):
    """
    Modèle de données représentant une entrée individuelle de meilleur score.

    Garantit que le nom respecte le format attendu (maximum 10 caractères
    alphanumériques) et que le score est positif ou nul.
    """
    name: str = Field(max_length=10, pattern=r"^[a-zA-Z0-9 ]+$")
    score: int = Field(ge=0)


class Highscores(BaseModel):
    """
    Gestionnaire des meilleurs scores (Highscores) du jeu.

    S'occupe de stocker la liste des scores, de charger l'historique depuis
    un fichier JSON et de sauvegarder les nouvelles performances.
    """
    scores: list[HighscoresData] = Field(default_factory=list)
    file: Path = Path("src/setting/highscores.json")

    def save_highscores_to_json(self) -> None:
        """
        Sauvegarde les 10 meilleurs scores dans le fichier JSON.

        Trie la liste actuelle par score en ordre décroissant, puis écrit
        les 10 premières entrées dans le fichier de sauvegarde.
        """
        self.scores.sort(key=lambda x: x.score, reverse=True)
        with open(self.file, 'w') as f:
            json.dump(
                [score.model_dump() for score in self.scores[:10]],
                f,
                indent=4
            )

    def load_highscores(self) -> list[HighscoresData]:
        """
        Charge les meilleurs scores à partir du fichier JSON pour l'affichage.

        Crée l'arborescence du dossier et un fichier vide si celui-ci n'existe
        pas encore. En cas d'erreur de lecture, retourne une liste vide.

        Returns:
            list[HighscoresData]: Une liste d'objets contenant les noms et les
                                  scores.
        """
        self.file.parent.mkdir(parents=True, exist_ok=True)
        if not self.file.exists():
            self.file.write_text("[]", encoding='utf-8')
        try:
            data = json.loads(self.file.read_text(encoding='utf-8'))
            self.scores = [HighscoresData(**score) for score in data]
            return self.scores

        except Exception as e:
            print(f"Error: {e}")
            return []

    def add_score(self, name: str, score: int) -> None:
        """
        Ajoute une nouvelle performance au gestionnaire et sauvegarde le
        fichier.

        Args:
            name (str): Le nom ou pseudonyme du joueur.
            score (int): La valeur numérique du score obtenu.
        """
        new_score = HighscoresData(name=name, score=score)
        self.scores.append(new_score)
        self.save_highscores_to_json()

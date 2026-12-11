from __future__ import annotations
from typing import Any
import pygame
from pydantic import BaseModel, Field, model_validator, ConfigDict
from mazegenerator import MazeGenerator
from ..display import Color
from ..cfg import Config


class Cell(BaseModel):
    """
    Représente une cellule individuelle du labyrinthe.

    Gère ses coordonnées, la présence de murs dans les quatre directions,
    sa taille en pixels et sa représentation matricielle pour l'affichage.
    """
    coord: tuple[int, int]
    north: bool
    east: bool
    south: bool
    west: bool
    pixel_size: int
    matrix: list[list[int]] = Field(default_factory=list)

    @model_validator(mode='after')
    def _generate_matrix(self) -> 'Cell':
        """
        Génère une matrice 3x3 représentant la structure interne de la cellule.

        Définit les zones de murs , les zones de motifs pour les cellules
        fermées de tous les côtés, et l'espace vide en fonction des attributs
        directionnels.

        Returns:
            Cell: L'instance courante de la cellule avec sa matrice.
        """
        self.matrix = [
            [0 for _ in range(3)] for _ in range(3)]
        self.matrix[0][0] = 1
        self.matrix[2][0] = 1
        self.matrix[0][2] = 1
        self.matrix[2][2] = 1

        for y in range(3):
            for x in range(3):
                n_wall = self.north and (y < 1)
                s_wall = self.south and (y > 1)
                o_wall = self.west and (x < 1)
                e_wall = self.east and (x > 1)

                if n_wall or s_wall or o_wall or e_wall:
                    self.matrix[y][x] = 1

                if self.north and self.east and self.south and self.west:
                    self.matrix[y][x] = -1
        return self

    def draw_cell(self) -> Any:
        """
        Génère la surface graphique pygame de la cellule.

        Construit le visuel de la cellule pixel par pixel en interprétant
        les données de sa matrice interne (murs, motifs de fond ou chemin).

        Returns:
            Any: La surface pygame représentant la cellule dessinée.
        """
        surf_cell = pygame.Surface((self.pixel_size, self.pixel_size))

        t = int(self.pixel_size * 0.07)
        u = int(self.pixel_size * 0.93)

        for y in range(self.pixel_size):
            for x in range(self.pixel_size):
                if y <= t:
                    a: int = 0
                elif y >= u:
                    a = 2
                else:
                    a = 1
                if x <= t:
                    b: int = 0
                elif x > u:
                    b = 2
                else:
                    b = 1
                if self.matrix[a][b] == 1:
                    surf_cell.set_at((x, y), Color.WALL)
                elif self.matrix[a][b] == -1:
                    surf_cell.set_at((x, y), Color.PATTERN)
                else:
                    surf_cell.set_at((x, y), Color.BACKGROUND)
        return surf_cell


class Maze(BaseModel):
    """
    Classe représentant la grille complète du labyrinthe.

    Contient la logique pour instancier la grille, générer la disposition
    aléatoire ou parfaite via un générateur externe
    et assembler l'image globale.
    """
    height: int
    width: int
    perfect: bool = False
    seed: int
    pixel_size: int
    list_cell: list[Cell] = Field(default_factory=list)
    maze_img: Any | None = None
    size_maze: tuple[int, int] = (0, 0)

    @model_validator(mode='after')
    def generate_maze(self) -> 'Maze':
        """
        Génère la disposition du labyrinthe à l'aide de MazeGenerator.

        Initialise la liste de cellules (`list_cell`) avec la configuration
        des murs générée (nord, est, sud, ouest) pour chaque coordonnée.

        Returns:
            Maze: L'instance courante du labyrinthe généré.
        """
        maze = MazeGenerator(size=(self.width, self.height),
                             perfect=self.perfect,
                             seed=self.seed)
        for line, elem in enumerate(maze.maze):
            for col, cel in enumerate(elem):
                self.list_cell.append(Cell(coord=(col, line),
                                           north=cel & 1,
                                           east=(cel >> 1) & 1,
                                           south=(cel >> 2) & 1,
                                           west=(cel >> 3) & 1,
                                           pixel_size=self.pixel_size))

        return self

    @model_validator(mode='after')
    def draw_maze(self) -> Any:
        """
        Assemble l'image finale du labyrinthe à partir des surfaces
        individuelles.

        Calcule la taille totale du labyrinthe, crée une surface globale et y
        colle l'image de chaque cellule (générée par `draw_cell`).

        Returns:
            Maze: L'instance courante mise à jour avec l'image `maze_img`.
        """
        cols = max(cell.coord[0] for cell in self.list_cell) + 1
        rows = max(cell.coord[1] for cell in self.list_cell) + 1

        width_maze = cols * self.pixel_size
        height_maze = rows * self.pixel_size

        self.maze_img = pygame.Surface((width_maze, height_maze))

        for cell in self.list_cell:
            surf_cell = cell.draw_cell()
            x = cell.coord[0] * self.pixel_size
            y = cell.coord[1] * self.pixel_size

            self.maze_img.blit(surf_cell, (x, y))
        self.size_maze = (width_maze, height_maze)
        return self


class PacGum(BaseModel):
    """
    Représente une pac-gomme (classique ou super) pouvant être mangée.

    Contient ses états d'activation, sa valeur en points et les surfaces
    graphiques nécessaires à son rendu sur la grille.
    """
    activate: bool
    super_pacgum: bool
    pixel_size: int
    img_activate: Any | None = None
    img_deactivate: Any | None = None
    coord_img: tuple[int, int] = (0, 0)
    points: int

    @model_validator(mode='after')
    def draw_pacgum(self) -> 'PacGum':
        """
        Crée les surfaces graphiques de la pac-gomme pour ses différents états.

        Dessine la représentation visuelle en tenant compte du type de
        pac-gomme et de son état (activée ou non).

        Returns:
            PacGum: L'instance courante mise à jour avec ses images générées.
        """
        size = (self.pixel_size, self.pixel_size)
        surf_pacgum_activate = pygame.Surface(size,
                                              pygame.SRCALPHA)
        surf_pacgum_deactivate = pygame.Surface(size,
                                                pygame.SRCALPHA)

        if self.super_pacgum and self.activate:
            t = self.pixel_size * 0.35
            u = self.pixel_size * 0.65
        elif self.activate:
            t = self.pixel_size * 0.45
            u = self.pixel_size * 0.55
        else:
            t = self.pixel_size
            u = 0
        for y in range(self.pixel_size):
            for x in range(self.pixel_size):
                if t < y < u and t < x < u:
                    surf_pacgum_activate.set_at((x, y), Color.PAC_GUMS)
                else:
                    surf_pacgum_activate.set_at((x, y), (0, 0, 0, 0))
                surf_pacgum_deactivate.set_at((x, y), (0, 0, 0, 0))
        self.img_activate = surf_pacgum_activate
        self.img_deactivate = surf_pacgum_deactivate
        return self


class PacGumLayer(BaseModel):
    """
    Gestionnaire global de toutes les pac-gommes présentes dans le niveau.

    S'occupe du placement initial des pac-gommes et de la mise à jour visuelle
    et logique lorsqu'elles sont mangées.
    """
    model_config = ConfigDict(arbitrary_types_allowed=True)
    maze: Maze
    list_pacgums: dict[tuple[int, int],
                       tuple[tuple[int, int],
                             PacGum]] = Field(default_factory=dict)
    pac_gum_layer: Any | None = None
    config: Config

    @model_validator(mode='after')
    def draw_pacgums(self) -> 'PacGumLayer':
        """
        Initialise la couche graphique et dispose les pac-gommes sur le
        labyrinthe.

        Détermine l'emplacement des pac-gommes classiques et des
        super pac-gommes.
        Calcule les points correspondants depuis la configuration
        et assemble la surface transparente contenant tous les objets.

        Returns:
            PacGumLayer: L'instance courante avec la couche graphique générée.
        """
        self.pac_gum_layer = pygame.Surface(self.maze.size_maze,
                                            pygame.SRCALPHA)
        coin = [(0, 0),
                (0, max(cell.coord[1] for cell in self.maze.list_cell)),
                (max(cell.coord[0] for cell in self.maze.list_cell), 0),
                (max(cell.coord[0] for cell in self.maze.list_cell),
                 max(cell.coord[1] for cell in self.maze.list_cell))]
        for cell in self.maze.list_cell:
            if cell.north and cell.east and cell.south and cell.west:
                act = False
            else:
                act = True
            if cell.coord in coin:
                super = True
            else:
                super = False

            x = cell.coord[0] * self.maze.pixel_size
            y = cell.coord[1] * self.maze.pixel_size

            if super:
                points = self.config.cfg['points_per_super_pacgum']
            else:
                points = self.config.cfg['points_per_pacgum']

            pacgum = PacGum(activate=act,
                            super_pacgum=super,
                            pixel_size=self.maze.pixel_size,
                            coord_img=(x, y),
                            points=points)
            self.list_pacgums[(cell.coord[0], cell.coord[1])] = ((x, y),
                                                                 pacgum)

            assert pacgum.img_activate is not None
            self.pac_gum_layer.blit(pacgum.img_activate, (x, y))
        return self

    def update_pacgumlayer(self, coord: tuple[int, int],
                           score: int,
                           count: int) -> tuple[int, bool, int]:
        """
        Met à jour l'état de la couche lorsqu'une entité interagit avec une
        cellule.

        Vérifie si une pac-gomme est présente et active aux coordonnées
        indiquées. Si c'est le cas, elle est désactivée, effacée visuellement
        de la surface, le score est augmenté et le compteur de gommes
        restantes est décrémenté.

        Args:
            coord (tuple[int, int]): Les coordonnées (x, y) de la cellule.
            score (int): Le score actuel du joueur.
            count (int): Le nombre restant de pac-gommes sur le plateau.

        Returns:
            tuple[int, bool, int]: Un tuple contenant le nouveau score,
                                   un booléen indiquant si c'était une super
                                   pac-gomme, et le nouveau compteur.
        """
        assert self.pac_gum_layer is not None
        coord_img, pacgum = self.list_pacgums[coord]
        vulnerability = pacgum.activate and pacgum.super_pacgum
        if pacgum.activate:
            pacgum.activate = False
            score += pacgum.points
            count -= 1
            for y in range(pacgum.pixel_size):
                for x in range(pacgum.pixel_size):

                    pixel_x = coord_img[0] + x
                    pixel_y = coord_img[1] + y

                    self.pac_gum_layer.set_at((pixel_x, pixel_y), (0, 0, 0, 0))

        return score, vulnerability, count

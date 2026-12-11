from __future__ import annotations
import math
import time
import pygame
from collections import deque
from typing import Any, Optional
from enum import StrEnum, auto
from pydantic import BaseModel, model_validator, ConfigDict
from ..display import GhostColor, Color
from .maze import Cell
from ..path import resource_path


class Direction(StrEnum):
    """
    Énumération définissant les mouvements possibles du jeu.

    Les mouvements incluent le haut, le bas, la gauche et la droite.
    """
    UP = auto()
    DOWN = auto()
    LEFT = auto()
    RIGHT = auto()


class Mode(StrEnum):
    """
    Énumération définissant les différents comportements des fantômes.
    """
    BLINKY = auto()
    PINKY = auto()
    INKY = auto()
    CLYDE = auto()
    LEAK = auto()


class Characters(BaseModel):
    """
    Classe de base représentant une entité mobile sur la grille.

    Gère la cellule actuelle, la cellule de destination, la vitesse
    de déplacement et les différents états d'animation de l'entité.
    """
    model_config = ConfigDict(arbitrary_types_allowed=True)
    current_cell: Cell
    dest_cell: Cell
    list_cell: list[Cell]
    dict_cell: dict[tuple[int, int], Cell] = {}
    pixel_size: int
    coord_img: tuple[float, float] = (0, 0)
    img: dict[Direction, Any] = {}
    speed: float = 2
    current_dir: Direction | None = Direction.RIGHT
    next_dir: Direction | None = None
    moving: bool = False
    animation_frame: int = 0
    animation_counter: int = 0
    animation_speed: int = 10

    @model_validator(mode='after')
    def initialise(self) -> Characters:
        self.dict_cell = {cell.coord: cell for cell in self.list_cell}
        return self

    def get_coord_img(self, cell: Cell) -> tuple[int, int]:
        """
        Calcule les coordonnées en pixels d'une cellule donnée.

        Args:
            cell (Cell): La cellule de la grille.

        Returns:
            tuple[int, int]: Les coordonnées (x, y) de l'image en pixels.
        """
        rayon = int(self.pixel_size / 4)
        x_img = (
            cell.coord[0] * self.pixel_size +
            int(self.pixel_size / 2) - rayon + 1)
        y_img = (
            cell.coord[1] * self.pixel_size +
            int(self.pixel_size / 2) - rayon + 1)
        coord_img = (x_img, y_img)
        return coord_img

    def move(self, direction: Direction) -> None:
        """
        Définit la cellule de destination en fonction de la direction choisie.

        Args:
            direction (Direction): La direction dans laquelle l'entité doit
                                   se déplacer.
        """
        x = self.current_cell.coord[0]
        y = self.current_cell.coord[1]
        if direction == Direction.UP and not self.current_cell.north:
            self.dest_cell = self.dict_cell[(x, y - 1)]
        elif direction == Direction.DOWN and not self.current_cell.south:
            self.dest_cell = self.dict_cell[(x, y + 1)]
        elif direction == Direction.RIGHT and not self.current_cell.east:
            self.dest_cell = self.dict_cell[(x + 1, y)]
        elif direction == Direction.LEFT and not self.current_cell.west:
            self.dest_cell = self.dict_cell[(x - 1, y)]

    def update_position(self) -> None:
        """
        Met à jour la position spatiale de l'entité de manière fluide.

        Gère la transition en pixels d'une cellule à une autre en fonction de
        la vitesse, et détermine si l'entité est en mouvement ou a atteint
        sa destination.
        """
        x_o, y_o = self.coord_img
        x_d, y_d = self.get_coord_img(self.dest_cell)

        if (x_o, y_o) == (x_d, y_d):
            self.current_cell = self.dest_cell

            if self.next_dir is not None:
                self.move(direction=self.next_dir)

            if self.current_cell != self.dest_cell:
                self.current_dir = self.next_dir
                self.moving = True
            else:
                if self.current_dir is not None:
                    self.move(direction=self.current_dir)

                if self.current_cell != self.dest_cell:
                    self.moving = True
                else:
                    self.moving = False

        if self.moving:
            x_o, y_o = self.coord_img
            x_d, y_d = self.get_coord_img(self.dest_cell)

            if x_o < x_d:
                x_o = min(x_o + self.speed, x_d)
            elif x_o > x_d:
                x_o = max(x_o - self.speed, x_d)
            elif y_o < y_d:
                y_o = min(y_o + self.speed, y_d)
            elif y_o > y_d:
                y_o = max(y_o - self.speed, y_d)

            self.coord_img = (x_o, y_o)

    def update_animation(self) -> None:
        """
        Met à jour la frame d'animation de l'entité.

        Alterne entre les frames disponibles en fonction de la vitesse
        d'animation définie.
        """
        self.animation_counter += 1

        if self.animation_counter >= self.animation_speed:
            self.animation_counter = 0
            self.animation_frame = (self.animation_frame + 1) % 2


class PacMan(Characters):
    """
    Classe représentant Pac-Man contrôlé par le joueur.
    """
    @model_validator(mode='after')
    def initialize(self) -> PacMan:
        """
        Initialise les images de Pac-Man après la validation du modèle.

        Returns:
            PacMan: L'instance courante de Pac-Man.
        """
        self.define_imgs_pacman()
        return self

    def draw(self) -> Any:
        """
        Récupère la surface actuelle de Pac-Man prête à être affichée.

        Returns:
            Any: La surface pygame correspondant à la direction et la frame
                 actuelles.
        """
        assert self.current_dir is not None
        return self.img[self.current_dir]

    def define_imgs_pacman(self) -> None:
        """
        Génère et stocke les sprites de Pac-Man pour toutes les directions.
        """
        self.img = {
            Direction.UP: [
                self.create_pacman(Direction.UP, 30),
                self.create_pacman(Direction.UP, 0),
            ],
            Direction.DOWN: [
                self.create_pacman(Direction.DOWN, 30),
                self.create_pacman(Direction.DOWN, 0),
            ],
            Direction.LEFT: [
                self.create_pacman(Direction.LEFT, 30),
                self.create_pacman(Direction.LEFT, 0),
            ],
            Direction.RIGHT: [
                self.create_pacman(Direction.RIGHT, 30),
                self.create_pacman(Direction.RIGHT, 0),
            ],
        }

    def create_pacman(self, direction: Direction, mouth_angle: int) -> Any:
        """
        Génère procéduralement une surface pygame représentant Pac-Man.

        Args:
            direction (Direction): La direction vers laquelle la bouche
                                   s'ouvre.
            mouth_angle (int): L'angle d'ouverture de la bouche en degrés.

        Returns:
            Any: La surface pygame générée.
        """
        rayon = int(self.pixel_size / 4)
        surf_size = int(self.pixel_size / 2)

        surf = pygame.Surface((surf_size, surf_size))

        centre_x = int((surf_size - 1) / 2)
        centre_y = int((surf_size - 1) / 2)

        x = 0
        y = rayon
        d = 3 - (2 * rayon)

        while x <= y:
            for i in range(centre_x - x, centre_x + x + 1):
                self.draw_pixel(surf, i, centre_y + y, centre_x, centre_y,
                                direction, mouth_angle)
                self.draw_pixel(surf, i, centre_y - y, centre_x, centre_y,
                                direction, mouth_angle)

            for i in range(centre_x - y, centre_x + y + 1):
                self.draw_pixel(surf, i, centre_y + x, centre_x, centre_y,
                                direction, mouth_angle)
                self.draw_pixel(surf, i, centre_y - x, centre_x, centre_y,
                                direction, mouth_angle)

            if d < 0:
                d = d + (4 * x) + 6
            else:
                d = d + (4 * (x - y)) + 10
                y = y - 1

            x = x + 1

        return surf

    def draw_pixel(self, surf: Any,
                   x: int, y: int, centre_x: int, centre_y: int,
                   direction: Direction, mouth_angle: float) -> Any:
        """
        Dessine un pixel individuel sur la surface de Pac-Man selon les
        contraintes géométriques.

        Vérifie si le pixel donné se situe à l'intérieur du corps de Pac-Man
        (et en dehors de l'espace défini par l'ouverture de sa bouche).

        Args:
            surf (Any): La surface pygame sur laquelle dessiner.
            x (int): Coordonnée x du pixel.
            y (int): Coordonnée y du pixel.
            centre_x (int): Centre x du sprite.
            centre_y (int): Centre y du sprite.
            direction (Direction): Direction de Pac-Man.
            mouth_angle (float): Angle d'ouverture de la bouche.

        Returns:
            Any: L'instance courante mise à jour.
        """
        angles = {
            Direction.RIGHT: 0,
            Direction.DOWN: -math.pi / 2,
            Direction.LEFT: math.pi,
            Direction.UP: math.pi / 2
        }

        angle = math.atan2(
            centre_y - y,
            x - centre_x
        )

        mouth_angle = math.radians(mouth_angle)
        direction_angle = angles[direction]

        diff = math.atan2(
            math.sin(angle - direction_angle),
            math.cos(angle - direction_angle)
        )

        if abs(diff) > mouth_angle:
            surf.set_at(
                (x, y),
                Color.PACMAN
            )
        self.coord_img = self.get_coord_img(self.current_cell)
        return self


class Ghost(Characters):
    """
    Classe représentant un fantôme ennemi.

    Gère ses états de vulnérabilité, de mort, ainsi que son intelligence
    artificielle spécifique définie par son mode (Blinky, Pinky, etc.).
    """
    ghost_color: GhostColor = GhostColor.BLINKY
    pacman: PacMan
    ghost_img: Any = pygame.image.load(resource_path(
        "src/display/assets/ghosts/"
        f"{ghost_color}_right1.png"))
    surf_size: int = 0
    start_cell: Cell
    mode: Mode
    vulnerability: bool = False
    final_vulnerability: bool = False
    is_dead: bool = False
    blinky: Ghost | None = None
    is_waiting_to_respawn: bool = False
    respawn_time: float = 0.0

    @model_validator(mode='after')
    def initialize(self) -> Ghost:
        """
        Initialise l'image du personnage, sa taille et ses coordonnées
        initiales.

        Returns:
            Ghost: L'instance courante du fantôme.
        """
        self.define_imgs_ghost()
        self.surf_size = int(self.pixel_size / 2)
        self.coord_img = self.get_coord_img(self.current_cell)
        return self

    def draw(self) -> Any:
        """
        Récupère l'image appropriée du fantôme selon son état actuel.

        Gère l'affichage en fonction de son état.

        Returns:
            Any: La surface pygame redimensionnée du fantôme.
        """
        if self.is_dead:
            theme = 'dead'
        elif self.vulnerability and self.final_vulnerability:
            theme = 'final'
        elif self.vulnerability:
            theme = 'vulnerability'
        else:
            theme = self.ghost_color
        assert self.current_dir is not None
        ghost_img = pygame.transform.scale(
                    self.img[self.current_dir][theme][self.animation_frame],
                    (self.surf_size, self.surf_size))
        return ghost_img

    def define_imgs_ghost(self) -> Any:
        """
        Charge et stocke en mémoire les différents sprites des fantômes.

        Organise les images par direction et par thème/état
        (vulnérable, mort, ou par couleur).
        """
        self.img = {
            Direction.UP: {
                'vulnerability': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/vulnerability1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/vulnerability2.png"))],
                'final': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/vulnerability3.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/vulnerability2.png"))],
                'dead': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/DEAD_up.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/DEAD_up.png"))],
                'RED': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/RED_up1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/RED_up2.png"))],
                'ORANGE': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/ORANGE_up1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/ORANGE_up2.png"))],
                'PINK': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/PINK_up1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/PINK_up2.png"))],
                'CYAN': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/CYAN_up1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/CYAN_up2.png"))]
                },

            Direction.DOWN: {
                'vulnerability': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/vulnerability1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/vulnerability2.png"))],
                'final': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/vulnerability3.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/vulnerability2.png"))],
                'dead': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/DEAD_down.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/DEAD_down.png"))],
                'RED': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/RED_down1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/RED_down2.png"))],
                'ORANGE': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/ORANGE_down1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/ORANGE_down2.png"))],
                'PINK': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/PINK_down1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/PINK_down2.png"))],
                'CYAN': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/CYAN_down1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/CYAN_down2.png"))]
                },

            Direction.LEFT: {
                'vulnerability': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/vulnerability1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/vulnerability2.png"))],
                'final': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/vulnerability3.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/vulnerability2.png"))],
                'dead': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/DEAD_left.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/DEAD_left.png"))],
                'RED': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/RED_left1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/RED_left2.png"))],
                'ORANGE': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/ORANGE_left1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/ORANGE_left2.png"))],
                'PINK': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/PINK_left1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/PINK_left2.png"))],
                'CYAN': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/CYAN_left1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/CYAN_left2.png"))]
                },

            Direction.RIGHT: {
                'vulnerability': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/vulnerability1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/vulnerability2.png"))],
                'final': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/vulnerability3.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/vulnerability2.png"))],
                'dead': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/DEAD_right.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/DEAD_right.png"))],
                'RED': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/RED_right1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/RED_right2.png"))],
                'ORANGE': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/ORANGE_right1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/ORANGE_right2.png"))],
                'PINK': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/PINK_right1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/PINK_right2.png"))],
                'CYAN': [pygame.image.load(resource_path(
                    "src/display/assets/ghosts/CYAN_right1.png")),
                    pygame.image.load(resource_path(
                        "src/display/assets/ghosts/CYAN_right2.png"))]
                }}

    def update_ai(self) -> None:
        """
        Met à jour l'intelligence artificielle du fantôme.

        Détermine la cible et la prochaine direction à prendre en fonction
        de son mode de comportement (poursuite, anticipation, fuite,
        retour à la base).
        """
        cx, cy = self.current_cell.coord

        valid_moves = {}
        if not self.current_cell.north:
            valid_moves[Direction.UP] = (cx, cy - 1)
        if not self.current_cell.south:
            valid_moves[Direction.DOWN] = (cx, cy + 1)
        if not self.current_cell.east:
            valid_moves[Direction.RIGHT] = (cx + 1, cy)
        if not self.current_cell.west:
            valid_moves[Direction.LEFT] = (cx - 1, cy)

        opposites = {
            Direction.UP: Direction.DOWN,
            Direction.DOWN: Direction.UP,
            Direction.LEFT: Direction.RIGHT,
            Direction.RIGHT: Direction.LEFT
        }

        if self.current_dir in opposites:
            forbidden_dir = opposites[self.current_dir]
            if forbidden_dir in valid_moves and len(valid_moves) > 1:
                del valid_moves[forbidden_dir]

        if not valid_moves:
            return

        if getattr(self, 'is_dead', False) and (cx,
                                                cy) == self.start_cell.coord:
            if not getattr(self, 'is_waiting_to_respawn', False):
                self.is_waiting_to_respawn = True
                self.respawn_time = time.time()

            if time.time() - self.respawn_time >= 2.0:
                self.is_dead = False
                self.vulnerability = False
                self.is_waiting_to_respawn = False
            else:
                self.next_dir = None
                return

        if getattr(self, 'is_dead', False):
            target_coord = self.start_cell.coord

        else:
            px, py = self.pacman.current_cell.coord

            vectors = {
                Direction.UP: (0, -1),
                Direction.DOWN: (0, 1),
                Direction.LEFT: (-1, 0),
                Direction.RIGHT: (1, 0)
            }
            if self.pacman.current_dir:
                p_dx, p_dy = vectors.get(self.pacman.current_dir, (0, 0))

            target_coord = (px, py)

            if self.mode == Mode.BLINKY:
                target_coord = (px, py)

            elif self.mode == Mode.PINKY:
                target_coord = (px + 4 * p_dx, py + 4 * p_dy)

            elif self.mode == Mode.INKY:
                pivot_x = px + 2 * p_dx
                pivot_y = py + 2 * p_dy

                if self.blinky:
                    bx, by = self.blinky.current_cell.coord
                target_coord = (pivot_x + (pivot_x - bx),
                                pivot_y + (pivot_y - by))

            elif self.mode == Mode.CLYDE:
                dist_to_pacman_sq = (cx - px)**2 + (cy - py)**2
                y_max = max(cell.coord[1] for cell in self.list_cell)

                if dist_to_pacman_sq > 64:
                    target_coord = (px, py)
                else:
                    target_coord = (0, y_max)

        if getattr(self, 'vulnerability', False) and not getattr(self,
                                                                 'is_dead',
                                                                 False):
            px, py = self.pacman.current_cell.coord
            self.next_dir = max(valid_moves, key=lambda d: (
                (valid_moves[d][0] - px)**2 + (valid_moves[d][1] - py)**2))
        else:
            self.next_dir = self.get_bfs(valid_moves, target_coord)

    def get_bfs(self, valid_moves: dict[Direction, tuple[int, int]],
                target_coord: tuple[int, int]) -> Optional[Direction]:
        """
        Trouve la meilleure direction en calculant le chemin le plus court
        à travers les couloirs du labyrinthe (et non à vol d'oiseau).
        """
        if not valid_moves:
            return None

        queue: deque[tuple[tuple[int, int], Direction]] = deque()
        visited: set[tuple[int, int]] = set([self.current_cell.coord])

        for direction, coord in valid_moves.items():
            queue.append((coord, direction))
            visited.add(coord)

        while queue:
            curr_coord, initial_dir = queue.popleft()

            if curr_coord == target_coord:
                return initial_dir

            cell = self.dict_cell.get(curr_coord)
            if not cell:
                continue

            cx, cy = curr_coord
            neighbors = []
            if not cell.north:
                neighbors.append((cx, cy - 1))
            if not cell.south:
                neighbors.append((cx, cy + 1))
            if not cell.east:
                neighbors.append((cx + 1, cy))
            if not cell.west:
                neighbors.append((cx - 1, cy))

            for n in neighbors:
                if n not in visited:
                    visited.add(n)
                    queue.append((n, initial_dir))

        return next(iter(valid_moves))

import time
from typing import Any
import pygame
from pydantic import BaseModel, model_validator, ConfigDict
from .items import PacMan, Direction, Mode, Ghost
from .maze import Maze, PacGumLayer
from ..cfg import Config
from ..display import MenuWindow, GhostColor, Color
from ..path import resource_path


class GamePlay(BaseModel):
    """
    Gère la boucle principale et la logique de jouabilité du jeu.

    Contient l'état du jeu (victoire, défaite, score, vies), initialise
    les entités (labyrinthe, pac-gommes, personnages) et orchestre
    l'affichage et les interactions pendant une partie.
    """
    model_config = ConfigDict(arbitrary_types_allowed=True)

    height: int
    width: int
    pixel_size: int
    lives: int
    score: int
    config: Config
    level: int

    surf_game_size: tuple[int, int] = (0, 0)
    perfect: bool = False
    seed: int = 42
    speed: float = 1.2
    maze: Maze | None = None
    pacman: PacMan | None = None
    pacgums: PacGumLayer | None = None
    pacgums_count: int = 0
    ghosts: list[Ghost] = []
    run: bool = True
    pause: bool = False
    loose: bool = False
    win: bool = False
    force_quit: bool = False
    vulnerability_timer: float = 0.0

    @model_validator(mode='after')
    def generate_gameplay(self) -> 'GamePlay':
        """
        Génère le labyrinthe et calcule les dimensions de la zone de jeu.

        Returns:
            GamePlay: L'instance courante mise à jour avec le labyrinthe.
        """
        self.maze = Maze(height=self.height,
                         width=self.width,
                         perfect=self.perfect,
                         seed=self.seed,
                         pixel_size=self.pixel_size)

        cols = max(cell.coord[0] for cell in self.maze.list_cell) + 1
        rows = max(cell.coord[1] for cell in self.maze.list_cell) + 1

        width_gameplay = cols * self.pixel_size
        height_gameplay = rows * self.pixel_size
        self.surf_game_size = (width_gameplay, height_gameplay)

        return self

    @model_validator(mode='after')
    def generate_pacgums(self) -> 'GamePlay':
        """
        Génère la couche des pac-gommes et initialise les personnages.

        Returns:
            GamePlay: L'instance courante mise à jour avec les pac-gommes.
        """
        assert self.maze is not None
        self.pacgums = PacGumLayer(maze=self.maze,
                                   config=self.config)
        self.pacgums_count = len(self.pacgums.list_pacgums) - 18

        self.generate_perso()

        return self

    def generate_perso(self) -> 'GamePlay':
        """
        Instancie et place Pac-Man et les quatre fantômes sur la grille.

        Calcule la position centrale pour Pac-Man et répartit les fantômes
        (Blinky, Pinky, Inky, Clyde) dans les zones de départ
        définies par le labyrinthe.

        Returns:
            GamePlay: L'instance courante avec les personnages initialisés.
        """
        assert self.maze is not None
        x_med = int(max(cell.coord[0] for cell in self.maze.list_cell) / 2)
        y_med = int(max(cell.coord[1] for cell in self.maze.list_cell) / 2)

        x_max = max(cell.coord[0] for cell in self.maze.list_cell)
        y_max = max(cell.coord[1] for cell in self.maze.list_cell)
        self.pacman = PacMan(current_cell=[cell for cell in self.maze.list_cell
                                           if cell.coord == (x_med, y_med)][0],
                             dest_cell=[cell for cell in self.maze.list_cell
                                        if cell.coord == (x_med, y_med)][0],
                             list_cell=self.maze.list_cell,
                             pixel_size=self.pixel_size)

        self.ghosts = [
            Ghost(start_cell=[cell for cell in self.maze.list_cell
                              if cell.coord == (0, 0)][0],
                  current_cell=[cell for cell in self.maze.list_cell
                                if cell.coord == (0, 0)][0],
                  dest_cell=[cell for cell in self.maze.list_cell
                             if cell.coord == (0, 0)][0],
                  list_cell=self.maze.list_cell,
                  pixel_size=self.pixel_size,
                  ghost_color=GhostColor.BLINKY,
                  pacman=self.pacman,
                  mode=Mode.BLINKY,
                  speed=self.speed),
            Ghost(start_cell=[cell for cell in self.maze.list_cell
                              if cell.coord == (x_max, 0)][0],
                  current_cell=[cell for cell in self.maze.list_cell
                                if cell.coord == (x_max, 0)][0],
                  dest_cell=[cell for cell in self.maze.list_cell
                             if cell.coord == (x_max, 0)][0],
                  list_cell=self.maze.list_cell,
                  pixel_size=self.pixel_size,
                  ghost_color=GhostColor.PINKY,
                  pacman=self.pacman,
                  mode=Mode.PINKY,
                  speed=self.speed),
            Ghost(start_cell=[cell for cell in self.maze.list_cell
                              if cell.coord == (0, y_max)][0],
                  current_cell=[cell for cell in self.maze.list_cell
                                if cell.coord == (0, y_max)][0],
                  dest_cell=[cell for cell in self.maze.list_cell
                             if cell.coord == (0, y_max)][0],
                  list_cell=self.maze.list_cell,
                  pixel_size=self.pixel_size,
                  ghost_color=GhostColor.INKY,
                  pacman=self.pacman,
                  mode=Mode.INKY,
                  speed=self.speed),
            Ghost(start_cell=[cell for cell in self.maze.list_cell
                              if cell.coord == (x_max, y_max)][0],
                  current_cell=[cell for cell in self.maze.list_cell
                                if cell.coord == (x_max, y_max)][0],
                  dest_cell=[cell for cell in self.maze.list_cell
                             if cell.coord == (x_max, y_max)][0],
                  list_cell=self.maze.list_cell,
                  pixel_size=self.pixel_size,
                  ghost_color=GhostColor.CLYDE,
                  pacman=self.pacman,
                  mode=Mode.CLYDE,
                  speed=self.speed),
        ]
        self.ghosts[2].blinky = self.ghosts[0]
        return self

    def running(self,
                screen: pygame.Surface,
                score_font: Any) -> Any:
        """
        Exécute la boucle principale du niveau en cours.

        Gère le temps, le rendu graphique des entités, la physique,
        les états de vulnérabilité des fantômes et les conditions
        de fin de niveau (victoire, défaite ou temps écoulé).

        Args:
            screen (pygame.Surface): La surface principale d'affichage de la
                                     fenêtre.
            score_font (Any): La police utilisée pour les textes de l'UI.

        Returns:
            Any: La surface de jeu utilisée pendant la boucle d'exécution.
        """
        surf_gameplay = pygame.Surface(self.surf_game_size)
        clock = pygame.time.Clock()
        start_time = time.time()
        bonus_time = 5 * (self.level - 1)
        level_time = self.config.cfg['level_max_time'] + bonus_time
        reset_size = (self.surf_game_size[0], 300)
        reset_surface = pygame.Surface(reset_size)
        font = pygame.font.Font(resource_path(
                    'src/display/assets/emulogic.ttf'),
                    25
                )

        assert self.maze is not None
        assert self.pacgums is not None
        assert self.pacman is not None
        assert self.maze.maze_img is not None
        assert self.pacgums.pac_gum_layer is not None

        while self.run:
            self.handled_event()
            self.pacman.update_position()
            self.pacman.update_animation()
            surf_gameplay.blit(self.maze.maze_img, (0, 0))
            self.score, vulnerability, self.pacgums_count = (
                self.pacgums.update_pacgumlayer(
                    self.pacman.current_cell.coord, self.score,
                    self.pacgums_count))
            surf_gameplay.blit(self.pacgums.pac_gum_layer, (0, 0))
            assert self.pacman.current_dir is not None
            surf_gameplay.blit(
                self.pacman.img[self.pacman.current_dir]
                [self.pacman.animation_frame], self.pacman.coord_img)

            if vulnerability:
                for ghost in self.ghosts:
                    if not ghost.is_dead:
                        ghost.vulnerability = True
                self.vulnerability_timer = time.time()
            for ghost in self.ghosts:
                if 10 <= time.time() - self.vulnerability_timer <= 15:
                    ghost.final_vulnerability = True
                else:
                    ghost.final_vulnerability = False

            if self.vulnerability_timer > 0 and (
                    time.time() - self.vulnerability_timer >= 15):
                for ghost in self.ghosts:
                    ghost.vulnerability = False
                self.vulnerability_timer = 0.0
            for ghost in self.ghosts:
                x_o, y_o = ghost.coord_img
                x_d, y_d = ghost.get_coord_img(ghost.dest_cell)

                if (x_o, y_o) == (x_d, y_d):
                    ghost.update_ai()
                ghost.update_animation()
                ghost.update_position()
                img = ghost.draw()

                surf_gameplay.blit(img, ghost.coord_img)

                if self.collision(ghost) and ghost.vulnerability:
                    ghost.is_dead = True
                    self.score += self.config.cfg["points_per_ghost"]
                    ghost.vulnerability = False

                elif self.collision(ghost):
                    if not self.config.cfg['invincibility']:
                        self.loose = True

            actual_time = time.time()

            if actual_time - start_time >= 1.0:
                if not self.config.cfg['infinite_time']:
                    level_time -= 1
                    start_time = actual_time

            score_rect = score_font.render(f"Score: {self.score}", True,
                                           'white')

            lives_rect = score_font.render("Lives:", True, 'white')

            live_img = pygame.image.load(
                resource_path('src/display/assets/life.png'))
            live_surface = pygame.transform.scale(live_img, (25, 25))

            time_rect = score_font.render(
                f"Time: {level_time}", True, 'white')
            time_x = time_rect.get_size()[0]
            time_left = int((self.surf_game_size[0] - time_x) - 10)

            level_rect = score_font.render(f"Lvl: {self.level}/10", True,
                                           'white')

            game_rect = font.render('PAC MAN',
                                    True,
                                    Color.PACMAN)
            game_x = game_rect.get_size()[0]
            game_left = int((self.surf_game_size[0] - game_x + 10) / 2)

            if level_time == 0:
                self.loose = True
            if self.loose:
                self.run = False

            if self.pacgums_count == 0:
                self.win = True
            if self.config.cfg['next_level']:
                self.win = True
                self.config.cfg['next_level'] = False

            if self.win:
                self.run = False

            screen.blit(surf_gameplay, (15, 15))

            screen.blit(reset_surface, (0, self.surf_game_size[1] + 30))
            screen.blit(score_rect, (10, self.surf_game_size[1] + 30))
            screen.blit(lives_rect, (10, self.surf_game_size[1] + 60))
            screen.blit(time_rect, (time_left, self.surf_game_size[1] + 30))
            screen.blit(level_rect, (time_left, self.surf_game_size[1] + 60))
            screen.blit(game_rect, (game_left, self.surf_game_size[1] + 45))

            for index in range(self.lives):
                screen.blit(live_surface, (120 + (30 * index),
                                           self.surf_game_size[1] + 60))

            pygame.display.flip()
            clock.tick(90)
        return surf_gameplay

    def handled_event(self) -> None:
        """
        Traite les événements clavier et les interactions de l'utilisateur.

        Gère les commandes de déplacement de Pac-Man, la mise en pause
        du jeu et la fermeture de l'application.
        """
        if self.pacman is None:
            return
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.run = False
                self.force_quit = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE or \
                        event.key == pygame.K_SPACE:
                    game_size = pygame.display.get_window_size()
                    menu = MenuWindow(self.config)
                    if menu.is_over():
                        self.run = False
                        self.force_quit = True
                    else:
                        pygame.display.set_mode(game_size)
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                self.pacman.next_dir = Direction.LEFT
            elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                self.pacman.next_dir = Direction.RIGHT
            elif keys[pygame.K_UP] or keys[pygame.K_w]:
                self.pacman.next_dir = Direction.UP
            elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
                self.pacman.next_dir = Direction.DOWN

    def collision(self, ghost: Ghost) -> bool:
        """
        Détecte la collision spatiale entre Pac-Man et un fantôme spécifique.

        Utilise une marge d'erreur pour réduire les masques de collision
        et éviter les heurts trop punitifs sur les bords des sprites.

        Args:
            ghost (Ghost): L'instance du fantôme à tester contre Pac-Man.

        Returns:
            bool: True si une collision active est détectée, False sinon.
        """
        if self.pacman is None:
            return False
        margin = self.pixel_size // 3

        x_min_pacman = self.pacman.coord_img[0] + margin
        y_min_pacman = self.pacman.coord_img[1] + margin
        x_max_pacman = self.pacman.coord_img[0] + self.pixel_size - margin
        y_max_pacman = self.pacman.coord_img[1] + self.pixel_size - margin

        x_min_ghost = ghost.coord_img[0] + margin
        y_min_ghost = ghost.coord_img[1] + margin
        x_max_ghost = ghost.coord_img[0] + self.pixel_size - margin
        y_max_ghost = ghost.coord_img[1] + self.pixel_size - margin

        to_separate = (x_max_pacman < x_min_ghost
                       or x_min_pacman > x_max_ghost
                       or y_max_pacman < y_min_ghost
                       or y_min_pacman > y_max_ghost
                       )

        if not to_separate and not ghost.is_dead:
            return True

        return False

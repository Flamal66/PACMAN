import sys
from random import randint
from typing import Any
import pygame
from ..cfg import Config
from ..system import GamePlay
from .end_window import EndWindow, EndMode
from ..path import resource_path


class MazeWindow():
    def __init__(self, highscores: Any):
        self.highscores = highscores
        self.score_font = pygame.font.Font(resource_path(
            'src/display/assets/emulogic.ttf'),
            17)
        self.clock = pygame.time.Clock()
        self.lives = 0
        self.score = 0
        self.level = 0

    def launch(self, config: Config) -> None:
        '''Lance la fenêtre du jeu'''
        pygame.display.set_caption("PAC MAN")
        self.lives = config.cfg['lives']
        running = True

        for _ in range(10):
            self.level += 1
            if self.level == 1:
                game = GamePlay(height=14,
                                width=14,
                                pixel_size=50,
                                lives=self.lives, score=self.score,
                                config=config,
                                level=self.level
                                )
            else:
                running = True
                game = GamePlay(height=13 + self.level,
                                width=13 + self.level,
                                pixel_size=50,
                                lives=self.lives,
                                score=self.score,
                                config=config,
                                seed=randint(1, sys.maxsize),
                                speed=((self.level - 1) % 2) + 0.8,
                                level=self.level)
            maze = game.maze
            if maze is None:
                raise RuntimeError("GamePlay n'a pas créé de maze")

            cols = max(cell.coord[0] for cell in maze.list_cell) + 1
            rows = max(cell.coord[1] for cell in maze.list_cell) + 1
            width_screen = cols * game.pixel_size + 30
            height_screen = rows * game.pixel_size + 100
            screen = pygame.display.set_mode((width_screen, height_screen))
            force_quit = False

            while running:
                game.running(screen, self.score_font)
                if game.force_quit:
                    running = False
                    force_quit = True
                    break

                if (game.loose and game.lives == 0):
                    self.score = game.score
                    end_window = EndWindow(config=config,
                                           mode=EndMode.LOOSE)
                    name = end_window.launch(score=self.score)
                    running = False
                    force_quit = True
                    try:
                        self.highscores.add_score(name, self.score)
                    except Exception as e:
                        print(e)

                elif game.loose:
                    self.score = game.score
                    self.lives -= 1
                    game.lives = self.lives
                    game.run = True
                    game.loose = False
                    game.generate_perso()

                elif game.win:
                    self.score = game.score
                    game.lives = self.lives
                    end_window = EndWindow(config=config,
                                           mode=EndMode.LEVEL_OK)
                    name = end_window.launch(score=self.score)
                    running = False
                    if self.level == 10:
                        end_window = EndWindow(config=config,
                                               mode=EndMode.WIN)
                        name = end_window.launch(score=self.score)
                        running = False
                        try:
                            self.highscores.add_score(name, self.score)
                        except Exception as e:
                            print(e)

                pygame.display.flip()
                self.clock.tick(60)

            if force_quit:
                break

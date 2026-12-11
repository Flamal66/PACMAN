import pygame
from .window import Window
from .Level_window import MazeWindow
from .color import Color
from .instructions_window import InstructionsWindow
from src.cfg import Config
from src.system import Highscores
from ..path import resource_path


class MainMenu(Window):
    def __init__(self, config: Config,
                 highscores: Highscores) -> None:
        '''Initialise la fenêtre du menu principal'''
        super().__init__(config)
        self.highscores = highscores
        self.instructions_font = self.score_font = pygame.font.Font(
                    resource_path(
                        'src/display/assets/emulogic.ttf'),
                    15
                )

    def launch(self) -> None:
        '''Lance la fenêtre du menu principal'''
        backscreen = pygame.image.load(resource_path(
                    "src/display/assets/pacman_front.png")).convert()
        backscreen = pygame.transform.scale(backscreen, (self.width,
                                                         self.height))
        offset_y = 330
        while self.running:
            title_background = self.title_background.render(
                'PAC MAN', True, Color.BACKGROUND)
            x_background = title_background.get_size()[0]
            left_background = int((self.width - x_background) / 2)

            title_rect = self.title_font.render('PAC MAN', True,
                                                Color.PACMAN)
            title_x = title_rect.get_size()[0]
            title_left = int((self.width - title_x) / 2)

            start_rect = self.font.render(
                "Press Space to start game...",
                True,
                Color.BACKGROUND
            )
            start_x = start_rect.get_size()[0]
            start_left = int((self.width - start_x) / 2)

            instr_rect = self.instructions_font.render(
                "Press I to see instructions...",
                True,
                Color.BACKGROUND
            )
            instr_x = instr_rect.get_size()[0]
            instr_left = int((self.width - instr_x) / 2)

            stop_rect = self.font.render(
                "Press Esc to quit game...",
                True,
                Color.BACKGROUND
            )
            stop_x = stop_rect.get_size()[0]
            stop_left = int((self.width - stop_x) / 2)

            highscores_rect = self.font.render(
                "Highscores:",
                True,
                Color.BACKGROUND
            )
            highscores_x = highscores_rect.get_size()[0]
            highscores_left = int((self.width - highscores_x) / 2)

            self.scores = self.highscores.scores
            self.screen.blit(backscreen, (0, 0))

            for index, score in enumerate(self.highscores.scores[:5], start=1):
                score_left_rect = self.score_font.render(
                    f"{index}. {score.name} - {score.score} pts",
                    True,
                    Color.BACKGROUND
                )
                self.screen.blit(score_left_rect, (100,
                                                   (offset_y + 50 * index)))

            offset_y = 330
            for index, score in enumerate(self.highscores.scores[5:10],
                                          start=6):
                score_right_rect = self.score_font.render(
                    f"{index}. {score.name} - {score.score} pts",
                    True,
                    Color.BACKGROUND
                )
                self.screen.blit(score_right_rect,
                                 (650, (offset_y + 50 * (index - 5))))
            self.screen.blit(title_background, (left_background, 10))
            self.screen.blit(title_rect, (title_left, 10))
            self.screen.blit(start_rect, (start_left, 200))
            self.screen.blit(instr_rect, (instr_left, 250))
            self.screen.blit(highscores_rect, (highscores_left, 320))
            self.screen.blit(stop_rect, (stop_left, self.height-45))

            self.handled_event()
            pygame.display.flip()

    def handled_event(self) -> None:
        '''Gère les événements de la fenêtre'''
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    maze_window = MazeWindow(highscores=self.highscores)
                    maze_window.launch(self.config)
                    self.screen = pygame.display.set_mode((self.width,
                                                           self.height))
                if event.key == pygame.K_i:
                    instructions = InstructionsWindow(config=self.config)
                    instructions.launch()
                if event.key == pygame.K_ESCAPE:
                    self.running = False

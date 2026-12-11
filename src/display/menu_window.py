from enum import Enum
import pygame
from .window import Window
from .cheats_menu import CheatsWindow
from src.cfg import Config


class Options(Enum):
    RESUME = 1
    CHEAT = 2
    QUIT = 3


class MenuWindow(Window):
    def __init__(self, config: Config) -> None:
        super().__init__(config)
        self.force_quit = False
        self.config = config
        self.options = [
            Options.RESUME,
            Options.CHEAT,
            Options.QUIT
        ]
        self.index = 0

    def launch(self) -> None:
        '''Lance la fenêtre du menu'''
        backround = pygame.Surface((self.width, self.height))

        for y in range(self.height):
            for x in range(self.width):
                backround.set_at((x, y), (0, 0, 0))

        title_rect = self.title_font.render("Menu", True, 'white')
        title_x = title_rect.get_size()[0]
        title_left = int((self.width - title_x) / 2)

        resume_rect = self.font.render("Resume", True, 'white')
        resume_x = resume_rect.get_size()[0]
        resume_left = int((self.width - resume_x) / 2)

        cheats_rect = self.font.render("Cheats", True, 'white')
        cheats_x = cheats_rect.get_size()[0]
        cheats_left = int((self.width - cheats_x) / 2)

        quit_rect = self.font.render("Quit", True, 'white')
        quit_x = quit_rect.get_size()[0]
        quit_left = int((self.width - quit_x) / 2)
        while self.running:
            self.handled_event()
            self.screen.blit(backround, (0, 0))
            self.screen.blit(title_rect, (title_left, 10))
            self.screen.blit(resume_rect, (resume_left, 250))
            self.screen.blit(cheats_rect, (cheats_left, 400))
            self.screen.blit(quit_rect, (quit_left, 550))

            if self.options[self.index] == Options.RESUME:
                y = 300
                for x in range(resume_left - 30, resume_left + resume_x + 30):
                    self.screen.set_at((x, y), (255, 255, 255))
            elif self.options[self.index] == Options.CHEAT:
                y = 450
                for x in range(cheats_left - 30, cheats_left + cheats_x + 30):
                    self.screen.set_at((x, y), (255, 255, 255))
            elif self.options[self.index] == Options.QUIT:
                y = 600
                for x in range(quit_left - 30, quit_left + quit_x + 30):
                    self.screen.set_at((x, y), (255, 255, 255))

            pygame.display.flip()

    def handled_event(self) -> None:
        '''Gère les événements de la fenêtre'''
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE or event.key == pygame.K_SPACE:
                    self.running = False
                if event.key == pygame.K_RETURN:
                    if self.options[self.index] == Options.RESUME:
                        self.running = False
                    elif self.options[self.index] == Options.QUIT:
                        self.running = False
                        self.force_quit = True
                    elif self.options[self.index] == Options.CHEAT:
                        cheats = CheatsWindow(self.config)
                        cheats.launch()
                if event.key == pygame.K_DOWN:
                    self.option_next()
                if event.key == pygame.K_UP:
                    self.option_prev()

    def option_next(self) -> None:
        '''Passe à l'option suivante dans le menu'''
        if self.index < len(self.options) - 1:
            self.index += 1
        else:
            self.index = 0

    def option_prev(self) -> None:
        '''Passe à l'option précédente dans le menu'''
        if self.index > 0:
            self.index -= 1
        else:
            self.index = len(self.options) - 1

    def is_over(self) -> bool:
        '''Retourne True si le menu est terminé, False sinon'''
        self.launch()
        if self.force_quit:
            return True
        else:
            return False

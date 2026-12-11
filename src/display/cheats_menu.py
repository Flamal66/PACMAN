from enum import StrEnum
import pygame
from .window import Window
from src.cfg import Config


class Options(StrEnum):
    INVINCIBILITY = 'invincibility'
    NEXT_LEVEL = 'next_level'
    INFINITE_TIME = 'infinite_time'


class CheatsWindow(Window):
    def __init__(self, config: Config) -> None:
        '''Initialise la fenêtre des cheats'''
        super().__init__(config)
        self.config = config
        self.options = [
            Options.INVINCIBILITY,
            Options.NEXT_LEVEL,
            Options.INFINITE_TIME
        ]
        self.index = 0

    def launch(self) -> None:
        '''Lance la fenêtre des cheats'''
        y_offset = 150
        background = pygame.Surface((self.width, self.height))

        for y in range(self.height):
            for x in range(self.width):
                background.set_at((x, y), (0, 0, 0))

        title_rect = self.title_font.render("Cheats", True, 'white')
        title_x = title_rect.get_size()[0]
        title_left = int((self.width - title_x) / 2)

        invincibility_rect = self.font.render('Invincibility', True,
                                              'white')
        next_lvl_rect = self.font.render("Next Level", True, 'white')
        infinite_rect = self.font.render("Infinite Time", True, 'white')
        on_rect = self.font.render('ON', True, 'white')
        on_x = on_rect.get_size()[0]
        off_rect = self.font.render('OFF', True, 'white')
        off_x = off_rect.get_size()[0]

        return_rect = self.font.render("Press ESC to resume...", True,
                                       'white')
        return_x = return_rect.get_size()[0]
        return_left = int(((self.width - return_x) / 2))

        while self.running:
            self.handled_event()
            self.screen.blit(background, (0, 0))
            self.screen.blit(title_rect, (title_left, 10))
            self.screen.blit(invincibility_rect, (50, 250))
            self.screen.blit(next_lvl_rect, (50, 400))
            self.screen.blit(infinite_rect, (50, 550))

            for index, option in enumerate(self.options):
                if self.config.cfg[option] is True:
                    self.screen.blit(on_rect,
                                     (self.width - 150, 250 + (
                                         y_offset * index)))
                    if self.index == index:
                        y = 300 + (y_offset * index)
                        for x in range(self.width - 150,
                                       self.width - 150 + on_x):
                            self.screen.set_at((x, y), (255, 255, 255))
                else:
                    self.screen.blit(off_rect,
                                     (self.width - 150, 250 + (
                                         y_offset * index)))
                    if self.index == index:
                        y = 300 + (y_offset * index)
                        for x in range(self.width - 150,
                                       self.width - 150 + off_x):
                            self.screen.set_at((x, y), (255, 255, 255))
            self.screen.blit(return_rect, (return_left, self.height - 50))

            pygame.display.flip()

    def handled_event(self) -> None:
        '''Gère les événements de la fenêtre'''
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                if event.key == pygame.K_RETURN:
                    option = self.options[self.index]
                    self.config.cfg[option] = not self.config.cfg[option]
                if event.key == pygame.K_DOWN:
                    self.option_next()
                if event.key == pygame.K_UP:
                    self.option_prev()

    def option_next(self) -> None:
        '''Passe à l'option suivante'''
        if self.index < len(self.options) - 1:
            self.index += 1
        else:
            self.index = 0

    def option_prev(self) -> None:
        '''Passe à l'option précédente'''
        if self.index > 0:
            self.index -= 1
        else:
            self.index = len(self.options) - 1

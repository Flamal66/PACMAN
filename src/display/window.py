import pygame
from ..cfg import Config
from ..path import resource_path


class Window:
    def __init__(self, config: Config, width: int = 1080, height: int = 720):
        '''Initialise la fenêtre'''
        pygame.display.set_caption("PAC MAN")
        self.width = width
        self.height = height
        self.running = True
        self.config = config
        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

        self.title_font2 = pygame.font.Font(resource_path(
                    'src/display/assets/emulogic.ttf'),
                    60
                )

        self.title_font = pygame.font.Font(resource_path(
            'src/display/assets/emulogic.ttf'),
            110
        )

        self.title_background = pygame.font.Font(resource_path(
            'src/display/assets/emulogic.ttf'),
            115
            )

        self.font = pygame.font.Font(resource_path(
            'src/display/assets/emulogic.ttf'),
            25
        )

        self.fonti = pygame.font.Font(resource_path(
            'src/display/assets/pixeloid.ttf'),
            30
        )

        self.score_font = pygame.font.Font(resource_path(
            'src/display/assets/emulogic.ttf'),
            17
        )

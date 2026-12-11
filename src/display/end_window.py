from __future__ import annotations
import re
import pygame
from enum import StrEnum, auto
from .window import Window
from .color import Color
from src.cfg import Config
from ..path import resource_path


class EndMode(StrEnum):
    WIN = auto()
    LOOSE = auto()
    LEVEL_OK = auto()


class EndWindow(Window):
    def __init__(self, config: Config, mode: EndMode) -> None:
        '''Initialise la fenêtre de fin de partie'''
        super().__init__(config)
        self.player_name: str = ""
        self.mode: EndMode = mode

    def launch(self, score: int) -> str:
        '''Lance la fenêtre de fin de partie'''
        pygame.key.start_text_input()
        if self.mode == EndMode.WIN:
            backscreen = pygame.image.load(resource_path(
                "src/display/assets/end_win.jpeg")).convert()
            text = "YOU WIN!"
            color = Color.GREEN

        elif self.mode == EndMode.LOOSE:
            backscreen = pygame.image.load(resource_path(
                "src/display/assets/end_loose.png")).convert()
            text = "GAME OVER"
            color = Color.RED

        elif self.mode == EndMode.LEVEL_OK:
            backscreen = pygame.image.load(resource_path(
                "src/display/assets/end_win.jpeg")).convert()
            text = "Level Complete!"
            color = Color.GREEN

        text_color = Color.GREEN
        backscreen = pygame.transform.scale(backscreen,
                                            (self.width, self.height))

        while self.running:
            self.handled_event()
            self.screen.blit(backscreen, (0, 0))

            if self.mode == EndMode.LEVEL_OK:
                title_rect = self.title_font2.render(text, True, color)
            else:
                title_rect = self.title_font.render(text, True, color)
            title_x = title_rect.get_size()[0]

            left = int((self.width - title_x) / 2)

            score_rect = self.font.render(
                f"Your score: {score} pts",
                True,
                text_color
            )
            score_x = score_rect.get_size()[0]
            left_score = int((self.width - score_x) / 2)

            name_rect = self.font.render(
                f"Name: {self.player_name}_",
                True,
                text_color
            )

            restart_rect = self.font.render(
                "Press Enter to validate",
                True,
                text_color
            )
            restart_x = restart_rect.get_size()[0]
            restart_left = int((self.width - restart_x) / 2)

            next_rect = self.font.render(
                            "Press Space to validate",
                            True,
                            text_color
                        )
            next_x = next_rect.get_size()[0]
            next_left = int((self.width - next_x) / 2)

            self.screen.blit(title_rect, (left, 10))
            if self.mode == EndMode.WIN or self.mode == EndMode.LOOSE:
                self.screen.blit(score_rect, (left_score, 250))
                self.screen.blit(name_rect, (self.width // 2 - 150, 300))
                self.screen.blit(restart_rect, (restart_left, 350))

            elif self.mode == EndMode.LEVEL_OK:
                self.screen.blit(next_rect, (next_left, 650))

            pygame.display.flip()

        pygame.key.stop_text_input()
        return self.player_name

    def handled_event(self) -> None:
        '''Gère les événements de la fenêtre'''
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.TEXTINPUT:
                if len(self.player_name) < 10 and re.match(r'^[a-zA-Z0-9 ]+$',
                                                           event.text):
                    self.player_name += event.text

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    self.player_name = self.player_name[:-1]

                elif event.key == pygame.K_SPACE:
                    if self.mode == EndMode.LEVEL_OK:
                        self.running = False

                elif event.key == pygame.K_RETURN:
                    if self.player_name.strip():
                        self.running = False

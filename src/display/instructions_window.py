import pygame
from .window import Window
from src.cfg import Config
from ..path import resource_path


class InstructionsWindow(Window):
    def __init__(self, config: Config) -> None:
        '''Initialise la fenêtre des instructions'''
        super().__init__(config)
        self.new_font = self.title_font = pygame.font.Font(
            resource_path(
                'src/display/assets/emulogic.ttf'),
            70
            )

    def launch(self) -> None:
        '''Lance la fenêtre des instructions'''
        while self.running:
            self.handled_event()
            for y in range(self.height):
                for x in range(self.width):
                    self.screen.set_at((x, y), (0, 0, 0))

            title_rect = self.new_font.render("Instructions", True, 'white')
            title_x, title_y = title_rect.get_size()
            title_left = int((self.width - title_x) / 2)
            for x in range(self.width - title_x,
                           self.width - (self.width - title_x)):
                self.screen.set_at((x, title_y + 20), (255, 255, 255))

            move_rect = self.fonti.render("Controls: WASD or ↑ ← ↓ →",
                                          True, 'white')
            move_x = move_rect.get_size()[0]
            move_left = int(((self.width - move_x) / 2))

            pause_rect = self.fonti.render("Freeze: SPACE or ESC",
                                           True, 'white')
            pause_x = pause_rect.get_size()[0]
            pause_left = int(((self.width - pause_x) / 2))

            menu_rect = self.fonti.render("Menu (in game): SPACE or ESC",
                                          True, 'white')
            menu_x = menu_rect.get_size()[0]
            menu_left = int(((self.width - menu_x) / 2))

            return_rect = self.fonti.render(
                "Press ESC to return to main menu...", True, 'white')
            return_x = return_rect.get_size()[0]
            return_left = int(((self.width - return_x) / 2))

            rules_rect = self.score_font.render(
                "The goal of Pac-Man is to complete all 10 levels ",
                True,
                'white'
                )
            rules_x = rules_rect.get_size()[0]
            rules_left = int((self.width - rules_x) / 2)

            rules_rect2 = self.score_font.render(
                "by eating all the dots and avoiding the ghosts. ",
                True,
                'white'
                )
            rules_x2 = rules_rect2.get_size()[0]
            rules_left2 = int((self.width - rules_x2) / 2)

            rules_rect3 = self.score_font.render(
                "Use the controls to move Pac-Man ",
                True,
                'white'
                )
            rules_x3 = rules_rect3.get_size()[0]
            rules_left3 = int((self.width - rules_x3) / 2)

            rules_rect4 = self.score_font.render(
                "through the maze, collect power-ups to eat ghosts ",
                True,
                'white'
                )
            rules_x4 = rules_rect4.get_size()[0]
            rules_left4 = int((self.width - rules_x4) / 2)

            rules_rect5 = self.score_font.render(
                "You lose a life if a ghost catches you, so be careful! ",
                True,
                'white'
                )
            rules_x5 = rules_rect5.get_size()[0]
            rules_left5 = int((self.width - rules_x5) / 2)

            rules_rect6 = self.score_font.render(
                "Finish all 10 levels to win the game.",
                True,
                'white'
                )
            rules_x6 = rules_rect6.get_size()[0]
            rules_left6 = int((self.width - rules_x6) / 2)

            self.screen.blit(title_rect, (title_left, 10))
            self.screen.blit(move_rect, (move_left, 150))
            self.screen.blit(pause_rect, (pause_left, 200))
            self.screen.blit(menu_rect, (menu_left, 250))
            self.screen.blit(return_rect, (return_left, self.height - 50))
            self.screen.blit(rules_rect, (rules_left, self.height - 380))
            self.screen.blit(rules_rect2, (rules_left2, self.height - 330))
            self.screen.blit(rules_rect3, (rules_left3, self.height - 280))
            self.screen.blit(rules_rect4, (rules_left4, self.height - 230))
            self.screen.blit(rules_rect5, (rules_left5, self.height - 180))
            self.screen.blit(rules_rect6, (rules_left6, self.height - 130))

            pygame.display.flip()

    def handled_event(self) -> None:
        '''Gère les événements de la fenêtre'''
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False

import pygame
from view.gui.GUIPage import GUIPage
from view.gui.Button import Button


class ActionButton(Button):
    def __init__(self, pos, width, height, action: str):
        super().__init__(pos, width, height)
        self.action = action

    def on_click(self):
        return self.action


class MainMenuGUI(GUIPage):

    screen: pygame.Surface

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.buttons = []

    def display(self):
        # Create a background
        background = pygame.Surface(self.screen.get_size())
        background = background.convert()
        background.fill(pygame.Color("white"))

        # Create and write some text!
        title_font = pygame.font.Font(None, 48)
        subtitle_font = pygame.font.Font(None, 30)
        title = title_font.render("Mu-Torere", False, pygame.Color("black"))
        subtitle = subtitle_font.render(
            "A game of strategy and wit and stuff like that",
            True,
            pygame.Color("black"),
        )

        title_pos = title.get_rect()
        title_pos.centerx = background.get_rect().centerx
        subtitle_pos = subtitle.get_rect()
        subtitle_pos.centerx = background.get_rect().centerx
        subtitle_pos.centery = background.get_rect().top + title.get_height()

        # Create main menu buttons
        self._add_button(
            ActionButton(
                (background.get_rect().centerx, background.get_rect().top),
                200,
                50,
                "QUIT_GAME",
            )
        )
        self._add_button(
            ActionButton(
                (background.get_rect().centerx, background.get_rect().top),
                200,
                50,
                "START_GAME",
            )
        )
        self._add_button(
            ActionButton(
                (background.get_rect().centerx, background.get_rect().top),
                200,
                50,
                "LOAD_GAME",
            )
        )
        self._add_button(
            ActionButton(
                (background.get_rect().centerx, background.get_rect().top),
                200,
                50,
                "READ_RULES",
            )
        )

        # Put them on the background and the background on the screen
        background.blit(title, title_pos)
        background.blit(subtitle, subtitle_pos)
        self.screen.blit(background, (0, 0))
        pygame.display.flip()

    def check_for_action(self):
        button_action = self._get_clicked_button_action()
        return button_action

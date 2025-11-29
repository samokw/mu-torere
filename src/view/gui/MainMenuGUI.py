import pygame

from view.Action import Action, ActionType
from view.gui.Button import Button, ButtonInfo
from view.gui.GUIPage import GUIPage
from view.gui.Text import Text

MAIN_MENU_TEXT = [("Mu-Torere", 48), ("A classic game of strategy", 30)]
TEXT_OFFSET = 10
MAIN_MENU_BUTTONS = [
    ButtonInfo(
        "Start Game",
        pygame.Color("forestgreen"),
        pygame.Color("white"),
        Action(ActionType.START_NEW_GAME),
    ),
    ButtonInfo(
        "Load Game",
        pygame.Color("forestgreen"),
        pygame.Color("white"),
        Action(ActionType.LOAD_GAME),
    ),
    ButtonInfo(
        "Read Rules",
        pygame.Color("forestgreen"),
        pygame.Color("white"),
        Action(ActionType.READ_RULES),
    ),
    ButtonInfo(
        "Quit Game",
        pygame.Color("forestgreen"),
        pygame.Color("white"),
        Action(ActionType.QUIT_GAME),
    ),
]

BUTTON_FROM_TITLE_OFFSET = 40
BUTTON_SIZE = (200, 40)
BUTTON_OFFSET = 20


class MainMenuGUI(GUIPage):

    screen: pygame.Surface
    buttons: list[Button]
    text: list[Text]

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.buttons = []
        self.text = []

    def display(self):
        # Create a background
        self.screen.fill(pygame.Color("white"))

        # Create and write some text!
        next_text_height = self.screen.get_rect().top

        for text_item in MAIN_MENU_TEXT:

            self.text.append(
                Text(
                    (
                        self.screen.get_rect().centerx,
                        next_text_height + (text_item[1] / 2),
                    ),
                    text_item[1],
                    text_item[0],
                    pygame.Color("black"),
                )
            )

            next_text_height = next_text_height + text_item[1] + TEXT_OFFSET

        for text in self.text:
            text.draw(self.screen)

        # Create main menu buttons
        next_button_pos = (
            self.screen.get_rect().centerx,
            next_text_height + BUTTON_FROM_TITLE_OFFSET,
        )
        for button_info in MAIN_MENU_BUTTONS:
            self._add_button(
                Button(next_button_pos, BUTTON_SIZE[0], BUTTON_SIZE[1], button_info)
            )

            next_button_pos = (
                next_button_pos[0],
                next_button_pos[1] + BUTTON_SIZE[1] + BUTTON_OFFSET,
            )
        for button in self.buttons:
            button.draw(self.screen)

        # Put them on the background and the background on the screen
        pygame.display.flip()

    def redraw_if_needed(self):
        for text in self.text:
            text.draw(self.screen)

        for button in self.buttons:
            button.draw(self.screen)

        pygame.display.flip()

    def check_for_action(self) -> Action | None:
        button_action = self._get_clicked_button_action()
        return button_action

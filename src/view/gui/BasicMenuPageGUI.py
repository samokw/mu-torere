import pygame

from view.Action import Action, ActionType
from view.gui.Button import Button, ButtonInfo
from view.gui.GUIPage import GUIPage
from view.gui.Text import Text
from view.gui.Theme import TextStyles, ThemeColours


class BasicMenuPageGUI(GUIPage):

    screen: pygame.Surface
    buttons: list[Button]
    text: list[Text]

    text_offset = 10
    button_config = []
    text_config = []
    button_from_text_offset = 40
    button_size = (350, 40)
    button_offset = 20

    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.buttons = []
        self.text = []

    def display(self):
        # Create a background
        self.screen.fill(pygame.Color("white"))

        # Create and write some text!
        next_text_height = self.screen.get_rect().top

        for text_item in self.text_config:

            self.text.append(
                Text(
                    (
                        self.screen.get_rect().centerx,
                        next_text_height + (text_item[1].height / 2),
                    ),
                    text_item[1],
                    text_item[0],
                )
            )

            next_text_height = next_text_height + text_item[1].height + self.text_offset

        # Create main menu buttons
        next_button_pos = (
            self.screen.get_rect().centerx,
            next_text_height + self.button_from_text_offset,
        )
        for button_info in self.button_config:
            self._add_button(
                Button(
                    next_button_pos,
                    self.button_size[0],
                    self.button_size[1],
                    button_info,
                )
            )

            next_button_pos = (
                next_button_pos[0],
                next_button_pos[1] + self.button_size[1] + self.button_offset,
            )

        self.redraw_if_needed()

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

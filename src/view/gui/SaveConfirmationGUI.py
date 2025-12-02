import pygame

from view.Action import Action, ActionType
from view.gui.Button import Button, ButtonInfo
from view.gui.BasicMenuPageGUI import BasicMenuPageGUI
from view.gui.Theme import ThemeColours, TextStyles


class SaveConfirmationGUI(BasicMenuPageGUI):

    text_config = []
    button_config = [
        ButtonInfo(
            "Continue",
            ThemeColours.QUIT_BUTTON_COLOUR,
            ThemeColours.BUTTON_TEXT_COLOUR,
            Action(ActionType.QUIT_GAME),
        ),
    ]

    def __init__(self, screen: pygame.Surface, successful_save: bool):
        self.screen = screen
        self.buttons = []
        self.text = []
        self.successful_save = successful_save

        self.text_config = (
            [
                ("", TextStyles.header_2()),
                ("Game successfully saved!", TextStyles.header_2()),
            ]
            if successful_save
            else [
                ("", TextStyles.header_2()),
                ("Save failed :(", TextStyles.header_2()),
            ]
        )

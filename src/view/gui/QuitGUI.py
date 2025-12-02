import pygame

from view.Action import Action, ActionType
from view.gui.Button import Button, ButtonInfo
from view.gui.BasicMenuPageGUI import BasicMenuPageGUI
from view.gui.Text import Text
from view.gui.Theme import TextStyles, ThemeColours


class QuitGUI(BasicMenuPageGUI):
    text_config = [
        ("", TextStyles.header_2()),
        ("Would you like to save before exiting?", TextStyles.header_2()),
    ]
    button_config = [
        ButtonInfo(
            "Save and Quit",
            ThemeColours.POSITIVE_BUTTON_COLOUR,
            ThemeColours.BUTTON_TEXT_COLOUR,
            Action(ActionType.QUIT_GAME, action_value=True),  # Save before quit
        ),
        ButtonInfo(
            "Quit Without Saving",
            ThemeColours.QUIT_BUTTON_COLOUR,
            ThemeColours.BUTTON_TEXT_COLOUR,
            Action(ActionType.QUIT_GAME, action_value=False),  # Don't save
        ),
    ]

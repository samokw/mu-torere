import pygame

from view.Action import Action, ActionType
from view.gui.Button import Button, ButtonInfo
from view.gui.BasicMenuPageGUI import BasicMenuPageGUI
from view.gui.Text import Text
from view.gui.TextInfo import TextInfo
from view.gui.Theme import TextStyles, ThemeColours


class MainMenuGUI(BasicMenuPageGUI):
    text_config = [
        (
            "Mu-Torere",
            TextStyles.header_1(),
        ),
        (
            "A classic game of strategy",
            TextStyles.header_2(),
        ),
    ]
    button_config = [
        ButtonInfo(
            "Start Game",
            ThemeColours.POSITIVE_BUTTON_COLOUR,
            ThemeColours.BUTTON_TEXT_COLOUR,
            Action(ActionType.START_NEW_GAME),
        ),
        ButtonInfo(
            "Load Game",
            ThemeColours.POSITIVE_BUTTON_COLOUR,
            ThemeColours.BUTTON_TEXT_COLOUR,
            Action(ActionType.LOAD_GAME),
        ),
        ButtonInfo(
            "Read Rules",
            ThemeColours.POSITIVE_BUTTON_COLOUR,
            ThemeColours.BUTTON_TEXT_COLOUR,
            Action(ActionType.READ_RULES),
        ),
        ButtonInfo(
            "Quit Game",
            ThemeColours.QUIT_BUTTON_COLOUR,
            ThemeColours.BUTTON_TEXT_COLOUR,
            Action(ActionType.QUIT_GAME),
        ),
    ]

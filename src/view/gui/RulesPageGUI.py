from view.Action import Action, ActionType
from view.gui.BasicMenuPageGUI import BasicMenuPageGUI
from view.gui.Button import ButtonInfo
from view.gui.Theme import TextStyles, ThemeColours


class RulesPageGUI(BasicMenuPageGUI):

    text_config = [
        ("", TextStyles.header_1()),
        (
            "Instructions for Mu-Torere",
            TextStyles.header_2(),
        ),
        ("", TextStyles.paragraph()),
        (
            "Players take turns moving their pieces to empty",
            TextStyles.paragraph(),
        ),
        (
            "adjacent slots or the middle if flanked by an enemy piece.",
            TextStyles.paragraph(),
        ),
        ("", TextStyles.paragraph()),
        (
            "To win, the enemy must have no available moves.",
            TextStyles.paragraph(),
        ),
        ("", TextStyles.paragraph()),
        (
            "How to play: Select a piece you own with a valid move.",
            TextStyles.paragraph(),
        ),
    ]
    button_config = [
        ButtonInfo(
            "Back to Menu",
            ThemeColours.RETURN_BUTTON_COLOUR,
            ThemeColours.BUTTON_TEXT_COLOUR,
            Action(ActionType.GO_BACK),
        )
    ]

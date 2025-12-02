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
        (
            "Mu Torere - Players take turns moving their pieces to empty adjacent slots or the",
            TextStyles.paragraph(),
        ),
        (
            "middle if flanked by an emnemy piece. To win the enemy must have no availble moves.",
            TextStyles.paragraph(),
        ),
        (
            "How to play - Select piece owned by you with a valid move available.",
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

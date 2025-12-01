from enum import Enum


class ActionType(Enum):
    QUIT_GAME = -1
    GO_BACK = 0
    START_NEW_GAME = 1
    LOAD_GAME = 2
    READ_RULES = 3
    SELECT_PIECE = 4
    SAVE_GAME = 5


class Action:

    def __init__(self, action_type: ActionType, action_value=None):
        self.action_type = action_type
        self.action_value = action_value

    def __str__(self):
        return f"{self.action_type}: {self.action_value}"

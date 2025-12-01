import sys

from controller.BaseController import BaseController
from model.Game import Game
from view.Action import ActionType
from view.View import View
from view.Action import ActionType


class QuitController(BaseController):

    def __init__(self, game: Game):
        self.game = game

    def run(self, views: list[View]):

        action = None
        while action is None or action.action_type != ActionType.QUIT_GAME:
            for view in views:
                view.display_quit_page()
            action = self.wait_for_next_action(views)

        # action_value is True if user wants to save, False otherwise
        if action.action_value is True:
            save_status = self.game.save_game()
            for view in views:
                view.display_save_status(save_status)
                self.wait_for_next_action(views)

        sys.exit(1)

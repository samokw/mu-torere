import sys

from controller.BaseController import BaseController
from model.Game import Game
from view.View import View
from view.Action import ActionType


class QuitController(BaseController):

    def __init__(self, game: Game):
        self.game = game

    def run(self, views: list[View]):

        retrieved_input = None
        while retrieved_input is None:
            for view in views:
                view.display_quit_page()
            retrieved_input = self.wait_for_next_action(views)

        if retrieved_input.action_type == ActionType.SAVE_GAME:
            save_status = self.game.save_game()
            for view in views:
                view.display_save_status(save_status)
                self.wait_for_next_action(views)

        sys.exit(1)

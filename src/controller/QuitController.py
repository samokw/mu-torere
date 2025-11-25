import sys

from controller.BaseController import BaseController
from model.Game import Game
from view.QuitPage import QuitPage
from view.View import View


class QuitController(BaseController):

    def __init__(self, game: Game):
        self.game = game

    def run(self, views: list[View]):

        retrieved_input = ""
        while not (retrieved_input == "y" or retrieved_input == "n"):
            for view in views:
                view.display_quit_page()
            retrieved_input = self.wait_for_next_action(views)
            retrieved_input = retrieved_input.lower()

        if retrieved_input == "y":
            save_status = self.game.save_game()
            for view in views:
                view.display_save_status(save_status)

        sys.exit(1)

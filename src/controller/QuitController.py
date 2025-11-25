import sys

from controller.BaseController import BaseController
from model.Game import Game
from view.QuitPage import QuitPage


class QuitController(BaseController):

    def __init__(self, game: Game):
        self.game = game

    def run(self):

        quit_page = QuitPage()

        input = ""
        while not (input == "y" or input == "n"):
            quit_page.display_page(None)
            retrieved_input = quit_page.get_input()
            input = retrieved_input.lower()

        if input == "y":
            successful_save = self.game.save_game()
            quit_page.print_save_status(successful_save)

        sys.exit(1)

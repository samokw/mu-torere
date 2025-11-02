from controller.BaseController import BaseController
from view.GamePage import GamePage


class GameController(BaseController):

    def run(self, game):

        # Displays a game page with the given game and continues
        # prompting the user for input until they select to return
        # to the menu.

        game_page = GamePage()
        game_page.display_page(game)
        input = game_page.get_input()

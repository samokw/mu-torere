from controller.BaseController import BaseController
from view.GamePage import GamePage


class GameController(BaseController):

    def run(self, game):

        # Displays a game page with the given game and continues
        # prompting the user for input until they select to return
        # to the menu.

        # while game is not won, keep asking for input
        #   display page
        #   validate move against current player
        #   make move if valid
        #   set error message if invalid
        #   continue to run again

        game_page = GamePage()
        game_page.display_page(game)
        input = game_page.get_input()

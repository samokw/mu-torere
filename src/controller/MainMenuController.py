import sys

from controller.BaseController import BaseController
from controller.GameController import GameController
from controller.RuleController import RuleController
from model.Game import Game
from view.MainMenu import MainMenu
from view.View import View


class MainMenuController(BaseController):
    def run(self, views: list[View]):
        page_input = None
        next_controller = None
        err_msg = ""

        while page_input is None or page_input.upper() not in ["S", "L", "I", "E"]:

            # Display menus and get input
            for view in views:
                view.display_main_menu(err_msg)
            page_input = self.wait_for_next_action(views)

            if page_input.upper() == "S":
                new_game = Game()
                next_controller = GameController(new_game)
            elif page_input.upper() == "L":
                loaded_game = Game()
                loaded_game = loaded_game.load_game()
                next_controller = GameController(loaded_game)
            elif page_input.upper() == "I":
                next_controller = RuleController(None)
            elif page_input.upper() == "QUIT_GAME":
                sys.exit(1)
                # next_controller = None
            else:
                err_msg = f"{page_input} is not a valid, please enter one of the displayed options"

        return next_controller

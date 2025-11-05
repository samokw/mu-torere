from controller.BaseController import BaseController
from controller.RuleController import RuleController
from controller.GameController import GameController
from view.MainMenu import MainMenu
from model.Game import Game
import sys


class MainMenuController(BaseController):
    def run(self):
        page = MainMenu()
        page.display_page((None, None))
        page_input = None
        next_controller = None

        while page_input is None or page_input.upper() not in ["S", "L", "I", "E"]:
            page_input = page.get_input()

            if page_input.upper() == "S":
                new_game = Game()
                next_controller = GameController(new_game)
            elif page_input.upper() == "L":
                # the class list has loadGame() returning a game, so I'm assuming its a class method
                loaded_game = Game.loadGame()
                next_controller = GameController(loaded_game)
            elif page_input.upper() == "I":
                next_controller = RuleController(None)
            elif page_input.upper() == "E":
                sys.exit(1)
                # next_controller = None
            else:
                page.display_page(
                    (
                        f"{page_input} is not a valid, please enter one of the displayed options",
                        None,
                    )
                )

        return next_controller

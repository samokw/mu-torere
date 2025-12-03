import sys

from controller.BaseController import BaseController
from controller.GameController import GameController
from controller.RuleController import RuleController
from model.Game import Game
from view.Action import ActionType
from view.View import View


class MainMenuController(BaseController):
    def run(self, views: list[View]):
        page_input = None
        next_controller = None
        err_msg = ""

        while next_controller is None:

            # Display menus and get input
            for view in views:
                view.display_main_menu(err_msg)
            page_input = self.wait_for_next_action(views)

            if page_input.action_type == ActionType.START_NEW_GAME:
                new_game = Game()
                next_controller = GameController(new_game)
            elif page_input.action_type == ActionType.LOAD_GAME:
                loaded_game = Game()
                loaded_game = loaded_game.load_game()

                if loaded_game is None:
                    err_msg = "Failed to load game!"
                    continue

                next_controller = GameController(loaded_game)
            elif page_input.action_type == ActionType.READ_RULES:
                next_controller = RuleController(None)
            elif page_input.action_type == ActionType.QUIT_GAME:
                sys.exit(1)
                # next_controller = None
            else:
                err_msg = f"{page_input} is not a valid action!"

        return next_controller

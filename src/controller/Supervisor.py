from BaseController import BaseController
from model.Game import Game
from controller.MainMenuController import MainMenuController


class Supervisor:
    def run_supervisor_loop(game: Game, initial_controller: BaseController):
        """
        Run the passed controller and then continue running whatever controller is
        returned from the previous one, until no controller is returned.
        Expects a valid Game object to be passed.
        """
        controller = initial_controller

        # Each controller returns a new controller to be run
        # after it. The Game model is passed to each one
        # through its `run()` method.
        #
        # Controllers are responsible for calling sys.exit() when the game needs to be exited
        while True:
            if new_controller is None:
                new_controller = MainMenuController()
            new_controller = controller.run(game)
            controller = new_controller

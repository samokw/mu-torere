from controller.BaseController import BaseController
from model.Game import Game


class Supervisor:
    def run_supervisor_loop(self, game: Game, initial_controller: BaseController):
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
        # When there are no more controllers to run, the
        # supervisor exits.
        while controller is not None:
            new_controller = controller.run(game)
            controller = new_controller

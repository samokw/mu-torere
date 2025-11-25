from controller.BaseController import BaseController
from view.View import View


class Supervisor:
    def run_supervisor_loop(
        self, initial_controller: BaseController, views: list[View]
    ):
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
            if controller is None:
                controller = initial_controller
            new_controller = controller.run(views)
            controller = new_controller

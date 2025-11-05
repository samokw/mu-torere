from controller.Supervisor import Supervisor
from controller.MainMenuController import MainMenuController
from model.Game import Game


def main():

    # Runs the supervisor, starting from a MainMenuController
    supervisor = Supervisor()
    supervisor.run_supervisor_loop(MainMenuController())


if __name__ == "__main__":
    main()

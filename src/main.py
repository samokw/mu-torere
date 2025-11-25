from controller.MainMenuController import MainMenuController
from controller.Supervisor import Supervisor


def main():

    # Runs the supervisor, starting from a MainMenuController
    supervisor = Supervisor()
    supervisor.run_supervisor_loop(MainMenuController())


if __name__ == "__main__":
    main()

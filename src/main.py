from controller.MainMenuController import MainMenuController
from controller.Supervisor import Supervisor
from view.TerminalView import TerminalView
from view.gui.PygameView import PygameView


def main():

    # Runs the supervisor, starting from a MainMenuController
    supervisor = Supervisor()
    views = [PygameView()]
    supervisor.run_supervisor_loop(MainMenuController(), views)


if __name__ == "__main__":
    main()

from controller.MainMenuController import MainMenuController
from controller.Supervisor import Supervisor
from view.gui.PygameView import PygameView
from view.TerminalView import TerminalView


def main():

    # Runs the supervisor, starting from a MainMenuController
    supervisor = Supervisor()
    # views = []
    views = [TerminalView(), PygameView()]
    supervisor.run_supervisor_loop(MainMenuController(), views)


if __name__ == "__main__":
    main()

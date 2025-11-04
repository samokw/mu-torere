from controller.Supervisor import Supervisor
from controller.GameController import GameController
from model.Game import Game


def main():

    # Creates a new game to play
    # TODO: Have this load a game instead, and
    # only create one if it couldn't load for
    # some reason (eg. nonexistent)
    game = Game()

    # Runs the supervisor, starting from a MainMenuController
    supervisor = Supervisor()
    supervisor.run_supervisor_loop(game, GameController())


if __name__ == "__main__":
    main()

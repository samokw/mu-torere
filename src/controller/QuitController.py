from controller.BaseController import BaseController
from model.Game import Game


class QuitController(BaseController):

    def __init__(self, game: Game):
        self.game = game

    def run(self):
        exit()

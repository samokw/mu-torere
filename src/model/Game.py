from model.Board import Board
from model.Player import Player
from model.Piece import Piece
from model.GameStatus import GameStatus


class Game:

    # THIS IS A STUB
    board: Board
    players: list[Player]
    status: GameStatus
    turn: int

    def __init__(self):

        self.board = Board()
        self.players = [
            Player(0, pieces=self.board.pieces[:4]),
            Player(1, pieces=self.board.pieces[4:]),
        ]
        self.status = GameStatus.InProgress
        self.turn = 0

    def save_game(self):
        pass

    def coin_toss(self) -> int:
        return 1

    def start_game(self, turn):
        pass

    def end_game(self) -> GameStatus:
        return GameStatus.WonByPlayer1

    def check_for_winner(self, board) -> GameStatus:
        return

    def switch_turn(self) -> int:
        if self.turn == 1:
            self.turn = 0
        else:
            self.turn = 1
        return self.turn

    def load_game(self) -> "Game":
        return None

    def __str__(self):
        string = "Game Object"
        string += "\nPlayers: " + str([str(player) for player in self.players])
        string += "\nStatus: " + str(self.status)
        string += "\nTurn: " + str(self.turn)
        string += "\nBoard: " + str(self.board)
        return string

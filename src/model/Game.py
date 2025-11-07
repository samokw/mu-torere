from model.Board import Board
from model.Player import Player
from model.Piece import Piece
from model.GameStatus import GameStatus

import random

class Game:
    """
    A class to represent a game

    Attributes:
        board (Board): the representation of the board
        players list[Player]: the list of players who are participating in the game
        status (Gamestatus): an enum presenting the progress of the game
        turn (int): a number representing who's turn it is
    """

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
        self.turn = self.coin_toss()

    def save_game(self):
        pass

    def coin_toss(self) -> int:
        return random.randint(0, 1)

    def start_game(self, turn):
        """
        changes the game status to be in progress
        """
        self.status = GameStatus.InProgress

    def end_game(self) -> GameStatus:
        """
        ends game, by checking if there is a winner ans returning the updated status
        """
        new_status = self.check_for_winner(self.board)
        if new_status is not None:
            self.status = new_status
        return self.status

    def check_for_winner(self, board) -> GameStatus:
        """
        checks whether either player has no legal moves left.
        returns a GameStatus enum value (InProgress, WonByPlayer1, WonByPlayer2).
        """
        positions = board.positions
        def has_legal_move(player_turn: int) -> bool:
            for index, piece_id in enumerate(positions):
                # the empty spot
                if piece_id == 0:
                    continue
                if board.is_legal(positions,index, player_turn):
                    return True
            return False

        if not has_legal_move(0):
            return GameStatus.WonByPlayer2
        if not has_legal_move(1):
            return GameStatus.WonByPlayer1

        return GameStatus.InProgress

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

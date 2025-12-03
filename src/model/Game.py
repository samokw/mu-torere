import random
from pathlib import Path

from model.Board import Board
from model.GameStatus import GameStatus
from model.Player import Player

SAVE_FILE_NAME = "MuTorereSave.txt"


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

        try:
            opened_file = Path.open(Path(SAVE_FILE_NAME), "w")
        except IOError:
            return False

        lines_to_write = []
        lines_to_write.append(str(self.turn) + "\n")
        for piece_id in self.board.positions:
            lines_to_write.append(str(piece_id) + "\n")
        opened_file.writelines(lines_to_write)
        opened_file.close()
        return True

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
                if board.is_legal(positions, index, player_turn):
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
        try:
            opened_file = Path.open(Path(SAVE_FILE_NAME), "r")
        except IOError:
            return None

        read_lines = opened_file.readlines()
        opened_file.close()

        new_game = Game()
        try:
            new_game.turn = int(read_lines[0])
            for i in range(len(new_game.board.positions)):
                new_game.board.positions[i] = int(read_lines[i + 1])
        except:
            return None

        new_game.status = new_game.check_for_winner(new_game.board)
        return new_game

    def __str__(self):
        string = "Game Object"
        string += "\nPlayers: " + str([str(player) for player in self.players])
        string += "\nStatus: " + str(self.status)
        string += "\nTurn: " + str(self.turn)
        string += "\nBoard: " + str(self.board)
        return string

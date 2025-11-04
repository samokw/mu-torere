from model.Piece import Piece


class Board:

    # THIS IS A STUB
    positions: list[int]
    pieces: list[Piece]

    def __init__(self):
        self.positions = [0, 1, 2, 3, 4, 5, 6, 7, 8]
        self.pieces = [
            Piece(1),
            Piece(2),
            Piece(3),
            Piece(4),
            Piece(5),
            Piece(6),
            Piece(7),
            Piece(8),
        ]

    def is_legal(self, positions, userInput, turn) -> bool:
        return True

    def make_move(self, turn, userInput):
        pass

    def update_board(self, positions, userInput):
        pass

    def __str__(self):
        string = "Board:"
        string += "\nPositions: " + str(self.positions)
        string += "\nPieces: " + str([str(piece) for piece in self.pieces])

        return string

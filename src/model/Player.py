from model.Piece import Piece


class Player:
    """
    A class to represent a player

    Atrributes:
        player_id (int): the id of the player
        pieces (list[Piece]): the pieces the player owns
    """

    def __init__(self, player_id: int, pieces: list[Piece]):
        """initialize a new player"""
        self.player_id = player_id
        self.pieces = pieces

    def is_owned(self, user_input: int) -> bool:
        """checks if a piece is owned by the current player"""
        return user_input in [piece.piece_id for piece in self.pieces]

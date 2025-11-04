class Piece:
    """
    A class to represent a piece

    Atrributes:
        piece_id (int): the id of the player
    """

    def __init__(self, piece_id: int):
        """initialize a new player"""
        self.piece_id = piece_id

    def __str__(self):
        return "Piece #" + str(self.piece_id)

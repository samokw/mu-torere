class Piece:
    """
    A class to represent a piece

    Attributes:
        piece_id (int): the id of the piece
        player_id (int): the id of the player, if the player id is 0 its unassigned
    """

    def __init__(self, piece_id: int):
        """initialize a new piece"""
        self.piece_id = piece_id

    def __str__(self):
        return "Piece #" + str(self.piece_id)
    
    @property
    def player_id(self) -> int:
        return self.__player_id

    @property
    def is_assigned(self) -> bool:
        """checks if player_id has been assigned (1 or 2)"""
        return self.__player_id != 0

    @player_id.setter
    def player_id(self, id):
        self.__player_id = id

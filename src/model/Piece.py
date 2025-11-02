from Player import Player
class Piece:
    def __init__(self, piece_id: int, ownership: Player):
        self.piece_id = piece_id
        self.ownership = ownership
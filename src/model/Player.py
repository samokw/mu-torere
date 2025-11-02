from Piece import Piece

class Player:
    def __init__(self, player_id: int, pieces: list[Piece], user_input: int):
        self.player_id = player_id
        self.pieces = pieces
        self.user_input = user_input

        for p in pieces:
            p.ownership = self

    def is_owned(self, user_input: int) -> bool: 
        match = next((p for p in self.pieces if p.piece_id == user_input and p.ownership is self), None)
        return match is not None



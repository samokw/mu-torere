from model.Piece import Piece


from Piece import Piece

class Board:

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


    def __check_adjacent_enemy(self, positions, turn, user_input) -> bool:
        def piece_owner(id):
            return 0 if 1 <= id <= 4 else 1
        
        if user_input == 0:
            return False
        
        prev = 8 if user_input == 1 else user_input - 1
        next = 1 if user_input == 8 else user_input + 1

        prev_id = positions[prev]
        next_id = positions[next]

        return (piece_owner(prev_id) != turn) or (piece_owner(next_id) != turn)

    def __check_adjacent_empty(self, position, user_input) -> bool:
        if user_input == 0:
            return False
        
        prev = 8 if user_input == 1 else user_input - 1
        next = 1 if user_input == 8 else user_input + 1

        return position[prev] == 0 or position[next] == 0

    def __check_middle_spot(self, positions) -> bool:
        return positions[0] == 0


    def is_legal(self, positions, user_input, turn) -> bool:
        if not (0 <= user_input <= 8):
            return False
        
        piece_id = positions[user_input]
        if piece_id == 0:
            return False
        
        piece_owner = 0 if piece_id (1 <= piece_id <= 4) else 1
        if piece_owner != turn:
            return False
        
        if user_input == 0:
            return any(positions[i] == 0 for i in range(1, 9))
        
        if self.__check_adjacent_empty(positions, user_input):
            return True
        
        if self.__check_middle_spot(positions) and self.__check_adjacent_enemy(positions, turn, user_input):
            return True


    def make_move(self, turn, user_input):
        if self.is_legal(self.positions, user_input, turn):
            if user_input == 0:
                for i in range(1, 9):
                    if self.positions[i] == 0:
                        self.positions[user_input], self.positions[i] = self.positions[i], self.positions[user_input]
                        return

            prev = 8 if user_input == 1 else user_input - 1
            next = 1 if user_input == 8 else user_input + 1

            if self.positions[next] == 0:
                self.positions[user_input], self.positions[next] = self.positions[next], self.positions[user_input]
                return

            if self.positions[prev] == 0:
                self.positions[user_input], self.positions[prev] = self.positions[prev], self.positions[user_input]
                return
    
            if self.__check_middle_spot(self.positions) and self.__check_adjacent_enemy(self.positions, turn, user_input):
                self.positions[user_input], self.positions[0] = self.positions[0], self.positions[user_input]
                return

    def __str__(self):
        string = "Board:"
        string += "\nPositions: " + str(self.positions)
        string += "\nPieces: " + str([str(piece) for piece in self.pieces])

        return string

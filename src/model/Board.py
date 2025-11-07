from model.Piece import Piece


class Board:
    """
    A class to represent a board

    Attributes:
        position list[int]: the presentation of the board, 0 is the empty stop and 1-8 represent the piece_id
        pieces list[Piece]: the pieces of a board
    """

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
        if user_input == 0:
            return False

        prev_index = 8 if user_input == 1 else user_input - 1
        next_index = 1 if user_input == 8 else user_input + 1

        prev_piece_id = positions[prev_index]
        next_piece_id = positions[next_index]

        prev_owner = self.__owner_of_piece_id(prev_piece_id)
        next_owner = self.__owner_of_piece_id(next_piece_id)

        return (prev_owner != turn) or (next_owner != turn)

    def __check_adjacent_empty(self, position, user_input) -> bool:
        if user_input == 0:
            return False

        prev_index = 8 if user_input == 1 else user_input - 1
        next_index = 1 if user_input == 8 else user_input + 1

        return position[prev_index] == 0 or position[next_index] == 0

    def __check_middle_spot(self, positions) -> bool:
        return positions[0] == 0

    def is_legal(self, positions, user_input, turn) -> bool:

        if positions == None:
            positions = self.positions

        if not (0 <= user_input <= 8):
            return False

        piece_id = positions[user_input]
        if piece_id == 0:
            return False

        piece_owner = self.__owner_of_piece_id(piece_id)

        if piece_owner is None or piece_owner != turn:
            return False

        if user_input == 0:
            return any(positions[i] == 0 for i in range(1, 9))

        if self.__check_adjacent_empty(positions, user_input):
            return True

        if self.__check_middle_spot(positions) and self.__check_adjacent_enemy(
            positions, turn, user_input
        ):
            return True

        return False

    def make_move(self, positions, turn, user_input):
        if self.is_legal(positions, user_input, turn):
            if user_input == 0:
                for i in range(1, 9):
                    if positions[i] == 0:
                        positions[user_input], positions[i] = (
                            positions[i],
                            positions[user_input],
                        )
                        return

            prev_index = 8 if user_input == 1 else user_input - 1
            next_index = 1 if user_input == 8 else user_input + 1

            # check if the next position in the ring the empty position, and swap
            if positions[next_index] == 0:
                positions[user_input], positions[next_index] = (
                    positions[next_index],
                    positions[user_input],
                )
                return

            # check if the previous position in the ring is the empty position, and swap
            if positions[prev_index] == 0:
                positions[user_input], positions[prev_index] = (
                    positions[prev_index],
                    positions[user_input],
                )
                return

            # check if the middle position is empty and your piece is adjacent to the enemy, and swap
            if self.__check_middle_spot(positions) and self.__check_adjacent_enemy(
                positions, turn, user_input
            ):
                positions[user_input], positions[0] = (
                    positions[0],
                    positions[user_input],
                )
                return

    def __owner_of_piece_id(self, piece_id: int):
        """Return the owner player id for a piece id.

        piece_id: 1-4 -> player 0, 5-8 -> player 1
        """
        return 0 if 1 <= piece_id <= 4 else 1

    def __str__(self):
        string = "Board:"
        string += "\nPositions: " + str(self.positions)
        string += "\nPieces: " + str([str(piece) for piece in self.pieces])

        return string

from model.Piece import Piece

# Board position constants
CENTER_POSITION = 0
RING_START = 1
RING_END = 8
TOTAL_POSITIONS = 9
EMPTY_SPACE = 0

# Piece ownership constants
PLAYER_0_PIECE_START = 1
PLAYER_0_PIECE_END = 4
PLAYER_1_PIECE_START = 5
PLAYER_1_PIECE_END = 8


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
        self.positions = [EMPTY_SPACE] + list(range(RING_START, RING_END + 1))
        self.pieces = [Piece(i) for i in range(RING_START, RING_END + 1)]

    def __check_adjacent_enemy(self, positions, turn, user_input) -> bool:
        if user_input == CENTER_POSITION:
            return False

        prev_index = RING_END if user_input == RING_START else user_input - 1
        next_index = RING_START if user_input == RING_END else user_input + 1

        prev_piece_id = positions[prev_index]
        next_piece_id = positions[next_index]

        prev_owner = self.__owner_of_piece_id(prev_piece_id)
        next_owner = self.__owner_of_piece_id(next_piece_id)

        return (prev_owner != turn) or (next_owner != turn)

    def __check_adjacent_empty(self, position, user_input) -> bool:
        if user_input == CENTER_POSITION:
            return False

        prev_index = RING_END if user_input == RING_START else user_input - 1
        next_index = RING_START if user_input == RING_END else user_input + 1

        return position[prev_index] == EMPTY_SPACE or position[next_index] == EMPTY_SPACE

    def __check_middle_spot(self, positions) -> bool:
        return positions[CENTER_POSITION] == EMPTY_SPACE

    def is_legal(self, positions, user_input, turn) -> bool:

        if positions == None:
            positions = self.positions

        if not (CENTER_POSITION <= user_input <= RING_END):
            return False

        piece_id = positions[user_input]
        if piece_id == EMPTY_SPACE:
            return False

        piece_owner = self.__owner_of_piece_id(piece_id)

        if piece_owner is None or piece_owner != turn:
            return False

        if user_input == CENTER_POSITION:
            return any(positions[i] == EMPTY_SPACE for i in range(RING_START, TOTAL_POSITIONS))

        if self.__check_adjacent_empty(positions, user_input):
            return True

        return self.__check_middle_spot(positions) and self.__check_adjacent_enemy(
            positions, turn, user_input
        )

    def make_move(self, positions, turn, user_input):
        if self.is_legal(positions, user_input, turn):
            if user_input == CENTER_POSITION:
                for i in range(RING_START, TOTAL_POSITIONS):
                    if positions[i] == EMPTY_SPACE:
                        positions[user_input], positions[i] = (
                            positions[i],
                            positions[user_input],
                        )
                        return

            prev_index = RING_END if user_input == RING_START else user_input - 1
            next_index = RING_START if user_input == RING_END else user_input + 1

            # check if the next position in the ring the empty position, and swap
            if positions[next_index] == EMPTY_SPACE:
                positions[user_input], positions[next_index] = (
                    positions[next_index],
                    positions[user_input],
                )
                return

            # check if the previous position in the ring is the empty position, and swap
            if positions[prev_index] == EMPTY_SPACE:
                positions[user_input], positions[prev_index] = (
                    positions[prev_index],
                    positions[user_input],
                )
                return

            # check if the middle position is empty and your piece is adjacent to the enemy, and swap
            if self.__check_middle_spot(positions) and self.__check_adjacent_enemy(
                positions, turn, user_input
            ):
                positions[user_input], positions[CENTER_POSITION] = (
                    positions[CENTER_POSITION],
                    positions[user_input],
                )
                return

    def __owner_of_piece_id(self, piece_id: int):
        """Return the owner player id for a piece id.

        piece_id: 1-4 -> player 0, 5-8 -> player 1
        """
        return 0 if PLAYER_0_PIECE_START <= piece_id <= PLAYER_0_PIECE_END else 1

    def __str__(self):
        string = "Board:"
        string += "\nPositions: " + str(self.positions)
        string += "\nPieces: " + str([str(piece) for piece in self.pieces])

        return string

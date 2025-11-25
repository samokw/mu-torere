from dataclasses import dataclass


@dataclass
class GameDTO:
    curr_player_id: str
    curr_board: list[int]
    error_msg: str
    curr_player_piece: list[int]
    piece_owners: dict[int, int]

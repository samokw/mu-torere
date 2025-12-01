from dataclasses import dataclass
from model.GameStatus import GameStatus


@dataclass
class GameDTO:
    curr_player_id: str
    curr_board: list[int]
    error_msg: str
    curr_player_piece: list[int]
    piece_owners: dict[int, int]
    status: GameStatus

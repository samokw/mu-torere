from dataclasses import dataclass
from typing import Optional


@dataclass
class GameDTO:
    curr_player_id: str
    curr_board: list[int]
    error_msg: str
    curr_player_piece: list[int]
    piece_owners: dict[int, int]
    winning_player: Optional[int] = None

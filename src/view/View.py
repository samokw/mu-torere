from abc import ABC, abstractmethod
from dto.GameDTO import GameDTO


class View(ABC):
    @abstractmethod
    def display_main_menu(err_msg: str):
        pass

    @abstractmethod
    def display_rules():
        pass

    @abstractmethod
    def display_quit_page():
        pass

    @abstractmethod
    def display_screen(err_msg: str, winning_player: int, game_data: GameDTO):
        pass

    @abstractmethod
    def get_next_action() -> str | None:
        pass

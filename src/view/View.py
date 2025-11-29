from abc import ABC, abstractmethod

from dto.GameDTO import GameDTO
from model.GameStatus import GameStatus
from view.Action import Action


class View(ABC):
    @abstractmethod
    def display_main_menu(self, err_msg: str):
        """
        Displays the main menu options
        """
        pass

    @abstractmethod
    def display_rules(self):
        """
        Displays the rules page
        """
        pass

    @abstractmethod
    def display_quit_page(self):
        """
        Displays the quit page, including the options of what to do when quitting
        """
        pass

    @abstractmethod
    def display_game_page(self, err_msg: str, game_data: GameDTO):
        """
        Displays an in progress game board
        """
        pass

    @abstractmethod
    def display_victory_page(
        self, err_msg: str, game_status: GameStatus, game_data: GameDTO
    ):
        """
        Displays a victory page including the final game board
        """
        pass

    @abstractmethod
    def display_save_status(self, status: bool):
        """
        Displays that a game saved successfully or unsuccessfully
        """
        pass

    @abstractmethod
    def get_next_action(self) -> Action | None:
        pass

    @abstractmethod
    def redraw_if_needed(self):
        pass

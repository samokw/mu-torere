from dto.GameDTO import GameDTO
from view.Action import Action, ActionType
from view.GamePage import GamePage
from view.MainMenu import MainMenu
from view.QuitPage import QuitPage
from view.RulesPage import RulesPage
from view.View import View


class TerminalView(View):

    def __init__(self):
        self.main_menu = MainMenu()
        self.rules_page = RulesPage()
        self.quit_page = QuitPage()
        self.game_page = GamePage()
        self.current_page = self.main_menu
        self.last_input = None

    def display_main_menu(self, err_msg: str):
        self.current_page = self.main_menu
        self.main_menu.print_screen_clear()
        self.main_menu.display_page(err_msg)

    def display_rules(self):
        self.current_page = self.rules_page
        self.rules_page.print_screen_clear()
        self.rules_page.display_page(None)

    def display_quit_page(self):
        self.current_page = self.quit_page
        self.quit_page.display_page(None)

    def display_game_page(self, err_msg: str, game_data: GameDTO):
        self.current_page = self.game_page
        game_data.error_msg = err_msg if err_msg else ""
        self.game_page.display_page(game_data)

    def display_victory_page(self, err_msg: str, game_data: GameDTO):
        self.current_page = self.game_page
        self.game_page.print_screen_clear()
        if err_msg:
            print(err_msg)
        self.game_page.print_win_screen(game_data.winning_player, game_data)

    def display_save_status(self, status: bool):
        self.quit_page.print_save_status(status)

    def get_next_action(self) -> Action | None:
        if self.current_page == self.main_menu:
            val = self._handle_main_menu_input()
            return val
        elif self.current_page == self.rules_page:
            return self._handle_rules_input()
        elif self.current_page == self.quit_page:
            return self._handle_quit_input()
        elif self.current_page == self.game_page:
            return self._handle_game_input()
        return None

    def _handle_main_menu_input(self) -> Action | None:
        user_input = self.main_menu.get_input().strip().upper()
        if user_input == "S":
            return Action(ActionType.START_NEW_GAME)
        elif user_input == "L":
            return Action(ActionType.LOAD_GAME)
        elif user_input == "I":
            return Action(ActionType.READ_RULES)
        elif user_input == "E":
            return Action(ActionType.QUIT_GAME)
        return None

    def _handle_rules_input(self) -> Action | None:
        if self.current_page.get_input():
            return Action(ActionType.GO_BACK)
        return None

    def _handle_quit_input(self) -> Action | None:
        user_input = self.quit_page.get_input().strip().upper()
        if user_input == "Y":
            return Action(ActionType.QUIT_GAME, action_value=True)  # Save before quit
        elif user_input == "N":
            return Action(ActionType.QUIT_GAME, action_value=False)  # Don't save
        return None

    def _handle_game_input(self) -> Action | None:
        user_input = self.game_page.get_input().strip().upper()
        if user_input == "E":
            return Action(ActionType.QUIT_GAME)
        elif user_input == "S":
            return Action(ActionType.START_NEW_GAME)
        elif user_input == "M":
            return Action(ActionType.GO_BACK)
        # Try to parse as piece selection (number)
        try:
            piece_num = int(user_input)
            return Action(ActionType.SELECT_PIECE, action_value=piece_num)
        except ValueError:
            return None

    def redraw_if_needed(self):
        pass

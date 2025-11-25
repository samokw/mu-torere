from view.View import View
from dto.GameDTO import GameDTO


class TerminalView(View):

    def display_main_menu(err_msg: str):
        pass

    def display_rules():
        pass

    def display_quit_page():
        pass

    def display_screen(err_msg: str, winning_player: int, game_data: GameDTO):
        pass

    def get_next_action() -> str | None:
        pass

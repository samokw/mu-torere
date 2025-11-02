from model.Game import Game
from model.Board import Board
from view.BasePage import BasePage


class GamePage(BasePage):

    def display_page(self, page_info: Game):

        player = page_info.get_first_player()
        print(f"Player {player.player_id} Turn")
        print(
            f"Select piece [{player.pieces[0].piece_id}-{player.pieces[-1].piece_id}]"
        )
        self.print_board_display(page_info.board)
        print("[E] Exit")

    def get_input(self):
        retrieved_input = input("Game Page Input:")
        return retrieved_input

    def print_board_display(self, game_board: Board):
        print("\033[92m" + " 5 " + "\033[94m" + "1")
        print("\033[92m" + "6" + " " + "\033[94m" + "2")
        print("\033[90m" + " " + "0")
        print("\033[92m" + "7" + " " + "\033[94m" + "3")
        print("\033[92m" + " 8 " + "\033[94m" + "4")

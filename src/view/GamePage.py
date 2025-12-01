from dto.GameDTO import GameDTO
from view.BasePage import BasePage
from view.non_blocking_input import non_blocking_input


class GamePage(BasePage):

    PLAYER_COLOURS = {0: "\033[92m", 1: "\033[94m"}

    def display_page(self, page_info: GameDTO):

        self.print_screen_clear()
        print(page_info.error_msg)
        print(f"Player {page_info.curr_player_id} Turn")
        if page_info.curr_player_piece:
            print(
                f"Select piece [{page_info.curr_player_piece[0]}-{page_info.curr_player_piece[-1]}]"
            )
        print(self.print_board_display(page_info))
        print("[E] Exit")
        print("Input: ", end="")

    def print_win_screen(self, winning_player: int, dto: GameDTO):
        print(f"Player {winning_player} is Victorious")
        print(self.print_board_display(dto))
        print("[S] Start New Game")
        print("[M] Main Menu")
        print("[E] Exit")
        print("Input: ", end="")

    def get_input(self):
        retrieved_input = non_blocking_input()
        return retrieved_input

    def print_board_display(self, dto: GameDTO):
        board_positions = dto.curr_board
        print_string = ""

        # Upper ring
        print_string += f" {self.colourize_piece_id(dto, board_positions[8])}   {self.colourize_piece_id(dto, board_positions[1])}\n"
        print_string += f"{self.colourize_piece_id(dto, board_positions[7])}     {self.colourize_piece_id(dto, board_positions[2])}\n"
        # Center
        print_string += f"   {self.colourize_piece_id(dto, board_positions[0])}\n"
        # Lower ring
        print_string += f"{self.colourize_piece_id(dto, board_positions[6])}     {self.colourize_piece_id(dto, board_positions[3])}\n"
        print_string += f" {self.colourize_piece_id(dto, board_positions[5])}   {self.colourize_piece_id(dto, board_positions[4])}\n"

        return print_string

    def colourize_piece_id(self, dto: GameDTO, piece_id: int):
        ownership = dto.piece_owners

        if piece_id in ownership:
            player_id = ownership[piece_id]
            return f"{GamePage.PLAYER_COLOURS.get(player_id, '')}{piece_id}\033[0m"

        return str(piece_id)

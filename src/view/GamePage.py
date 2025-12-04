from dto.GameDTO import GameDTO
from utils.BoardPosition import BoardPosition
from view.BasePage import BasePage
from view.non_blocking_input import non_blocking_input

# ANSI color codes - using bright colors for better visibility
CYAN = "\033[96m"       # Player 0 - bright cyan
YELLOW = "\033[93m"     # Player 1 - bright yellow  
DIM = "\033[2m"         # Dim for opponent pieces
BOLD = "\033[1m"        # Bold for current player
RED = "\033[91m"        # Red for errors
RESET = "\033[0m"       # Reset formatting
EMPTY_MARKER = "_"      # Clear marker for empty space

# Player color names for display
PLAYER_COLOR_NAMES = {0: "cyan", 1: "yellow"}


class GamePage(BasePage):

    PLAYER_COLOURS = {0: CYAN, 1: YELLOW}

    def display_page(self, page_info: GameDTO):

        self.print_screen_clear()
        
        # Show error in red if present
        if page_info.error_msg:
            print(f"{RED}{page_info.error_msg}{RESET}")
        
        # Show player turn with their color
        curr_player = int(page_info.curr_player_id)
        color_name = PLAYER_COLOR_NAMES.get(curr_player, "")
        player_color = self.PLAYER_COLOURS.get(curr_player, "")
        print(f"Player {page_info.curr_player_id} Turn ({player_color}{color_name}{RESET} pieces)")
        
        if page_info.curr_player_piece:
            print(
                f"Select piece [{page_info.curr_player_piece[0]}-{page_info.curr_player_piece[-1]}]"
            )
        print(self.print_board_display(page_info))
        print("[E] Exit")
        print("Input: ", end="", flush=True)

    def print_win_screen(self, winning_player: int, dto: GameDTO):
        print(f"Player {winning_player} is Victorious")
        print(self.print_board_display(dto))
        print("[S] Start New Game")
        print("[M] Main Menu")
        print("[E] Exit")
        print("Input: ", end="", flush=True)

    def get_input(self):
        return non_blocking_input()

    def print_board_display(self, dto: GameDTO):
        board_positions = dto.curr_board
        print_string = ""

        # Upper ring
        print_string += f" {self.colourize_piece_id(dto, board_positions[BoardPosition.TopLeft.value])}   {self.colourize_piece_id(dto, board_positions[BoardPosition.TopRight.value])}\n"
        print_string += f"{self.colourize_piece_id(dto, board_positions[BoardPosition.LeftTop.value])}     {self.colourize_piece_id(dto, board_positions[BoardPosition.RightTop.value])}\n"
        # Center
        print_string += f"   {self.colourize_piece_id(dto, board_positions[BoardPosition.Middle.value])}\n"
        # Lower ring
        print_string += f"{self.colourize_piece_id(dto, board_positions[BoardPosition.LeftBottom.value])}     {self.colourize_piece_id(dto, board_positions[BoardPosition.RightBottom.value])}\n"
        print_string += f" {self.colourize_piece_id(dto, board_positions[BoardPosition.BottomLeft.value])}   {self.colourize_piece_id(dto, board_positions[BoardPosition.BottomRight.value])}\n"

        return print_string

    def colourize_piece_id(self, dto: GameDTO, piece_id: int):
        """Colorize piece ID - highlight current player's pieces, dim opponent's."""
        # Empty space - show clear marker
        if piece_id == 0:
            return f"{DIM}{EMPTY_MARKER}{RESET}"
        
        ownership = dto.piece_owners
        curr_player = int(dto.curr_player_id)

        if piece_id in ownership:
            player_id = ownership[piece_id]
            color = GamePage.PLAYER_COLOURS.get(player_id, '')
            
            # Current player's pieces are bold and colored
            # Opponent's pieces are dimmed
            if player_id == curr_player:
                return f"{BOLD}{color}{piece_id}{RESET}"
            else:
                return f"{DIM}{color}{piece_id}{RESET}"

        return str(piece_id)

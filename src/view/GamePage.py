from model.Game import Game
from model.Board import Board
from model.Piece import Piece
from model.Player import Player
from view.BasePage import BasePage


class GamePage(BasePage):

    PLAYER_COLOURS = {0: "\033[92m", 1: "\033[94m"}

    def display_page(self, page_info: tuple[str, Game]):

        err_msg = page_info[0]
        game = page_info[1]

        player = game.players[game.turn]
        # self.print_screen_clear()
        print(err_msg)
        print(f"Player {player.player_id} Turn")
        print(
            f"Select piece [{player.pieces[0].piece_id}-{player.pieces[-1].piece_id}]"
        )
        print(self.print_board_display(game))
        print("[E] Exit")

    def print_win_screen(self, winning_player: int, game: Game):
        print(f"Player {winning_player} is Victorious")
        print(self.print_board_display(game))
        print("[S] Start New Game")
        print("[M] Main Menu")
        print("[E] Exit")

    def get_input(self):
        retrieved_input = input("Input: ")
        return retrieved_input

    def print_board_display(self, game: Game):
        board = game.board
        print_string = ""

        print_string += f" {self.colourize_piece_id(game, board.positions[8])}   {self.colourize_piece_id(game, board.positions[1])}\n"
        print_string += f"{self.colourize_piece_id(game, board.positions[7])}     {self.colourize_piece_id(game, board.positions[2])}\n"
        print_string += f"   {self.colourize_piece_id(game, board.positions[0])}\n"
        print_string += f"{self.colourize_piece_id(game, board.positions[6])}     {self.colourize_piece_id(game, board.positions[3])}\n"
        print_string += f" {self.colourize_piece_id(game, board.positions[5])}   {self.colourize_piece_id(game, board.positions[4])}\n"

        return print_string

    def get_piece_by_id(self, game_board: Board, piece_id: int) -> Piece:
        for piece in game_board.pieces:
            if piece.piece_id == piece_id:
                return piece

        # If no piece with the colour, returns None
        return None

    def get_player_for_piece(self, game: Game, piece: Piece) -> Player:
        players = game.players

        for player in players:
            if player.is_owned(piece.piece_id):
                return player

        return None

    def colourize_piece_id(self, game: Game, piece_id: int):

        piece_at_pos = self.get_piece_by_id(game.board, piece_id)

        if piece_at_pos is None:
            return str(piece_id)

        else:
            player = self.get_player_for_piece(game, piece_at_pos)
            return (
                f"{GamePage.PLAYER_COLOURS.get(player.player_id, '')}{piece_id}\033[0m"
            )

from controller.BaseController import BaseController
from view.GamePage import GamePage
from model.GameStatus import GameStatus
from controller.QuitController import QuitController
from model.Game import Game


class GameController(BaseController):

    def __init__(self, game: Game):
        self.game = game

    def run(self):

        # Displays a game page with the given game and continues
        # prompting the user for input until they select to return
        # to the menu.
        game = self.game
        game_page = GamePage()
        err_msg = ""
        while game.status == GameStatus.InProgress:
            # NOTE: This approach to getting current player makes me sad
            current_player = game.players[game.turn]

            game_page.display_page((err_msg, game))
            retrieved_input = game_page.get_input()

            # Exit if entered E or e
            if retrieved_input.lower() == "e":
                return QuitController()

            # Ensure given value is an integer and a valid piece
            try:
                piece_to_move = int(retrieved_input)
            except:
                err_msg = "Enter a piece ID or [E] to exit!"
                continue

            if not current_player.is_owned(piece_to_move):
                err_msg = "You do not own this piece!"
                continue

            # Validate the move is legal
            if not game.board.is_legal(None, piece_to_move, game.turn):
                err_msg = "You may not make that move!"
                continue

            # If we reached here, assume everything is valid.
            game.board.make_move(game.turn, piece_to_move)
            game.switch_turn()
            err_msg = ""

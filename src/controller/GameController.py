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
                return QuitController(game)

            # Ensure given value is an integer and a valid piece
            try:
                piece_to_move = int(retrieved_input)
                piece_position = game.board.positions.index(piece_to_move)
            except:
                err_msg = "Enter a piece ID or [E] to exit!"
                continue

            if not current_player.is_owned(piece_to_move):
                err_msg = "You do not own this piece!"
                continue

            # Validate the move is legal
            if not game.board.is_legal(game.board.positions, piece_position, game.turn):
                err_msg = "You may not make that move!"
                continue

            # If we reached here, assume everything is valid.
            game.board.make_move(game.board.positions, game.turn, piece_position)

            # Check if anyone won - if so, break out of loop
            if game.check_for_winner(game.board) != GameStatus.InProgress:
                game.end_game()
                break

            # Go to next turn if not
            game.switch_turn()
            err_msg = ""

        # Second loop to decide what to do after game is won
        while game.status != GameStatus.InProgress:
            game_page.print_win_screen(
                1 if game.status == GameStatus.WonByPlayer1 else 2, game
            )
            final_input = game_page.get_input()

            if final_input.lower() == "s":
                game = Game()
                game.start_game(game.coin_toss())
                return GameController(game)

            elif final_input.lower() == "m":
                return None

            elif final_input.lower() == "e":
                return QuitController(game)

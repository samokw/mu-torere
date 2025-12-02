from controller.BaseController import BaseController
from controller.QuitController import QuitController
from dto.GameDTO import GameDTO
from model.Game import Game
from model.GameStatus import GameStatus
from view.Action import ActionType
from view.View import View


class GameController(BaseController):

    def __init__(self, game: Game):
        self.game = game

    def _create_game_dto(self, err_msg: str, winning_player: int = None) -> GameDTO:
        game = self.game
        current_player = game.players[game.turn]

        # Create ownership map
        piece_owners = {}
        for player in game.players:
            for piece in player.pieces:
                piece_owners[piece.piece_id] = player.player_id

        return GameDTO(
            curr_player_id=str(current_player.player_id),
            curr_board=game.board.positions,
            error_msg=err_msg,
            curr_player_piece=[p.piece_id for p in current_player.pieces],
            piece_owners=piece_owners,
            winning_player=winning_player,
        )

    def run(self, views: list[View]):

        # Displays a game page with the given game and continues
        # prompting the user for input until they select to return
        # to the menu.
        game = self.game
        err_msg = ""
        while game.status == GameStatus.InProgress:
            # NOTE: This approach to getting current player makes me sad
            current_player = game.players[game.turn]

            # Display page and get input
            for view in views:
                view.display_game_page(err_msg, self._create_game_dto(err_msg))
            action = self.wait_for_next_action(views)

            # Exit if entered E or e
            if action.action_type == ActionType.QUIT_GAME:
                return QuitController(game)

            # Handle piece selection
            if (
                action.action_type != ActionType.SELECT_PIECE
                or action.action_value is None
            ):
                err_msg = "Enter a piece ID or [E] to exit!"
                continue

            # Ensure given value is a valid piece
            try:
                piece_to_move = action.action_value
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

        # TODO: Add specific error messege if MOVE_PIECE action is received telling player that game is over??

        # Second loop to decide what to do after game is won
        while game.status != GameStatus.InProgress:
            # Determine winning player from game status
            if game.status == GameStatus.WonByPlayer1:
                winning_player = 1
            elif game.status == GameStatus.WonByPlayer2:
                winning_player = 2
            else:
                winning_player = 0

            for view in views:
                view.display_victory_page(
                    err_msg, self._create_game_dto("", winning_player)
                )
            action = self.wait_for_next_action(views)

            if action.action_type == ActionType.START_NEW_GAME:
                game = Game()
                game.start_game(game.coin_toss())
                return GameController(game)

            if action.action_type == ActionType.GO_BACK:
                return None

            if action.action_type == ActionType.QUIT_GAME:
                return QuitController(game)

        return None

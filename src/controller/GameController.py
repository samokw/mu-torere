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

    def _get_winning_player(self, game_status: GameStatus) -> int:
        """Convert GameStatus to winning player number."""
        if game_status == GameStatus.WonByPlayer1:
            return 1
        if game_status == GameStatus.WonByPlayer2:
            return 2
        return 0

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
                err_msg = "Please enter a valid piece number or [E] to exit."
                continue

            # Ensure given value is a valid piece
            try:
                piece_to_move = action.action_value
                piece_position = game.board.positions.index(piece_to_move)
            except:
                err_msg = "Piece not found on the board. Please select a valid piece."
                continue

            if not current_player.is_owned(piece_to_move):
                err_msg = "That piece belongs to your opponent. Select one of your own pieces."
                continue

            # Validate the move is legal
            if not game.board.is_legal(game.board.positions, piece_position, game.turn):
                err_msg = "That piece has no available moves on the board."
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

        return self._run_victory_loop(views)

    def _run_victory_loop(self, views: list[View]):
        """Handle the victory screen loop after game ends."""
        game = self.game

        while game.status != GameStatus.InProgress:
            winning_player = self._get_winning_player(game.status)

            for view in views:
                view.display_victory_page(
                    "", self._create_game_dto("", winning_player)
                )
            action = self.wait_for_next_action(views)

            if action.action_type == ActionType.START_NEW_GAME:
                new_game = Game()
                new_game.start_game(new_game.coin_toss())
                return GameController(new_game)

            if action.action_type == ActionType.GO_BACK:
                return None

            if action.action_type == ActionType.QUIT_GAME:
                return QuitController(game)

        return None

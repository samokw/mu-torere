import pygame

from dto.GameDTO import GameDTO
from utils.BoardPosition import BoardPosition
from view.Action import Action, ActionType
from view.gui.BoardSpace import BoardSpace
from view.gui.Button import Button, ButtonInfo
from view.gui.GUIPage import GUIPage
from view.gui.Text import Text
from view.gui.Theme import TextStyles, ThemeColours

BOARD_PADDING = 40
BUTTON_OFFSET = 10
SCREEN_PADDING = (50, 20, 20, 20)
FONT_SIZE = TextStyles.paragraph().height
SPACE_RADIUS = 30
BOARDSPACE_OFFSET_VERT = SPACE_RADIUS * 4
BOARDSPACE_OFFSET_HOR = SPACE_RADIUS * 4
# board radius refers to the distance between the center of board and the board spaces
BOARD_RADIUS = BOARDSPACE_OFFSET_HOR * 3 / 2
PLAYER_COLORS = {"1": (pygame.Color("green"), "green"), "2": (pygame.Color("blue"), "blue"), "0": None}
EMPTY_COLOR = pygame.Color("gray")
BUTTON_SIZE = (125, 25)

GAME_BUTTONS = [
    ButtonInfo(
        "Exit Game",
        ThemeColours.POSITIVE_BUTTON_COLOUR,
        ThemeColours.BUTTON_TEXT_COLOUR,
        Action(ActionType.QUIT_GAME),
    )
]

GAME_OVER_BUTTONS = [
    ButtonInfo(
        "Start New Game",
        ThemeColours.POSITIVE_BUTTON_COLOUR,
        ThemeColours.BUTTON_TEXT_COLOUR,
        Action(ActionType.START_NEW_GAME),
    ),
    ButtonInfo(
        "Main Menu",
        ThemeColours.POSITIVE_BUTTON_COLOUR,
        ThemeColours.BUTTON_TEXT_COLOUR,
        Action(ActionType.GO_BACK),
    ),
]


class GamePageGUI(GUIPage):

    screen: pygame.Surface
    buttons: list[Button]
    text: list[Text]

    def __init__(self, screen: pygame.Surface, game_status: GameDTO | None):
        self.screen = screen
        self.game_status = game_status

        if game_status is None:
            # values of BoardPosition enum correspond to the id of the piece that starts in that position <- Not true anymore?
            self.board_space_map = [[p, p.value] for p in BoardPosition]
        else:
            self.board_space_map = [
                [p, game_status.curr_board[p.value]] for p in BoardPosition
            ]

        # self._add_button(
        #     Button(self.screen.get_rect().bottomleft, BUTTON_SIZE[0], BUTTON_SIZE[1], MAIN_MENU_BUTTONS[0])
        # )
        self.board_spaces = []
        self.text = []
        self.buttons = []
        self.winning_player = self.game_status.winning_player

    def display(self):
        # Create a background

        self.screen.fill(pygame.Color("white"))
        centerx = self.screen.get_rect().centerx
        centery = self.screen.get_rect().centery

        
        # Display text

        if self.winning_player == 0 or self.winning_player is None:
            self.text.append(
                Text(
                    (centerx, self.screen.get_rect().top + (FONT_SIZE / 2) + SCREEN_PADDING[0]),
                    TextStyles.paragraph(),
                    "Player "
                    + str(int(self.game_status.curr_player_id) + 1)
                    + "'s Turn (" + PLAYER_COLORS[str(int(self.game_status.curr_player_id) + 1)][1]
                    + " pieces)"
                )
            )
        else:
            self.text.append(
                Text(
                    (centerx, self.screen.get_rect().top + (FONT_SIZE / 2) + SCREEN_PADDING[0]),
                    TextStyles.paragraph(),
                    "Player " + str(self.winning_player) + " (" + 
                    PLAYER_COLORS[str(self.winning_player)][1]
                    + ") has won!",
                )
            )

        for text in self.text:
            text.draw(self.screen)
        

        # display board spaces and pieces

        for space in self.board_space_map:
            curr_pos = self.get_xy_from_position(space, centerx, centery)

            self.board_spaces.append(
                BoardSpace(curr_pos, space[0], SPACE_RADIUS, EMPTY_COLOR)
            )
        for space in self.board_spaces:
            curr_space_piece = self.game_status.curr_board[space.board_position.value]
            if curr_space_piece == 0:
                space.draw(None, self.screen)
            else:
                print(f"*****************space space is {space.board_position} {space.board_position.value} piece is {curr_space_piece} owner is {self.game_status.piece_owners[curr_space_piece]}")
                space.draw(
                    PLAYER_COLORS[
                        str(
                            self.game_status.piece_owners[curr_space_piece] + 1
                        )
                    ][0],
                    self.screen,
                )


        # display lines connecting board spaces

        for i in range(BoardPosition.TopLeft.value, BoardPosition.TopRight.value + 1):
            next_space = i + 1 if i < BoardPosition.TopRight.value else BoardPosition.TopLeft.value
            pygame.draw.line(self.screen,
                            pygame.Color("black"),
                            self.board_spaces[i].pos
                            ,self.board_spaces[next_space].pos,
                            width=2)
            pygame.draw.line(self.screen,
                            pygame.Color("black"),
                            self.board_spaces[i].pos,
                            self.board_spaces[BoardPosition.Middle.value].pos,
                            width=2)

        # display buttons for options when game is over
        
        next_button_pos = (
            self.screen.get_rect().centerx,
            self.screen.get_rect().bottom - BUTTON_SIZE[1] - SCREEN_PADDING[3],
        )

        if self.winning_player == 1 or self.winning_player == 2:
            for but_info in GAME_OVER_BUTTONS:
                self._add_button(
                    Button(next_button_pos, BUTTON_SIZE[0], BUTTON_SIZE[1], but_info)
                )
                next_button_pos = (
                    next_button_pos[0],
                    next_button_pos[1] - BUTTON_SIZE[1] - BUTTON_OFFSET,
                )

        # display the exit game button
        self._add_button(
            Button(next_button_pos, BUTTON_SIZE[0], BUTTON_SIZE[1], GAME_BUTTONS[0])
        )

        for button in self.buttons:
            button.draw(self.screen)

        # Put them on the background and the background on the screen
        pygame.display.flip()

    def redraw_if_needed(self):
        for text in self.text:
            text.draw(self.screen)
        
        for i in range(BoardPosition.TopLeft.value, BoardPosition.TopRight.value + 1):
            next_space = i + 1 if i < BoardPosition.TopRight.value else BoardPosition.TopLeft.value
            pygame.draw.line(self.screen,
                            pygame.Color("black"),
                            self.board_spaces[i].pos
                            ,self.board_spaces[next_space].pos,
                            width=2)
            pygame.draw.line(self.screen,
                            pygame.Color("black"),
                            self.board_spaces[i].pos,
                            self.board_spaces[BoardPosition.Middle.value].pos,
                            width=2)

        for space in self.board_spaces:
            curr_space_piece = self.game_status.curr_board[space.board_position.value]
            if curr_space_piece == 0:
                space.draw(None, self.screen)
            else:
                space.draw(
                    PLAYER_COLORS[
                        str(
                            self.game_status.piece_owners[
                                self.game_status.curr_board[space.board_position.value]
                            ]
                            + 1
                        )
                    ][0],
                    self.screen,
                )
        for button in self.buttons:
            button.draw(self.screen)

        

        pygame.display.flip()

    def check_for_action(self) -> Action | None:
        return self.get_clicked_space_action()

    def get_clicked_space_action(self) -> Action | None:
        click_pos = self._get_click_pos()
        if click_pos:
            for space in self.board_spaces:
                if space.check_click_bounds(click_pos):
                    returned_action = space.on_click()
                    # Game controller expects action_value to be the piece id of the selected piece
                    return Action(
                        returned_action.action_type,
                        self.game_status.curr_board[returned_action.action_value.value],
                    )
            for button in self.buttons:
                if button.check_click_bounds(click_pos):
                    return button.on_click()

        return None

    def get_xy_from_position(self, space: tuple[BoardPosition, int], centerx, centery):
        if space[0] == BoardPosition.TopRight:
            curr_pos = (centerx + 0.5 * BOARDSPACE_OFFSET_HOR, centery - BOARD_RADIUS)
        elif space[0] == BoardPosition.RightTop:
            curr_pos = (centerx + BOARD_RADIUS, centery - 0.5 * BOARDSPACE_OFFSET_VERT)
        elif space[0] == BoardPosition.RightBottom:
            curr_pos = (centerx + BOARD_RADIUS, centery + 0.5 * BOARDSPACE_OFFSET_VERT)
        elif space[0] == BoardPosition.BottomRight:
            curr_pos = (centerx + 0.5 * BOARDSPACE_OFFSET_HOR, centery + BOARD_RADIUS)
        elif space[0] == BoardPosition.BottomLeft:
            curr_pos = (centerx - 0.5 * BOARDSPACE_OFFSET_HOR, centery + BOARD_RADIUS)
        elif space[0] == BoardPosition.LeftBottom:
            curr_pos = (centerx - BOARD_RADIUS, centery + 0.5 * BOARDSPACE_OFFSET_VERT)
        elif space[0] == BoardPosition.LeftTop:
            curr_pos = (centerx - BOARD_RADIUS, centery - 0.5 * BOARDSPACE_OFFSET_VERT)
        elif space[0] == BoardPosition.TopLeft:
            curr_pos = (centerx - 0.5 * BOARDSPACE_OFFSET_HOR, centery - BOARD_RADIUS)
        elif space[0] == BoardPosition.Middle:
            curr_pos = (centerx, centery)
        return curr_pos

from view.View import View
from view.Action import Action, ActionType
from dto.GameDTO import GameDTO
from model.GameStatus import GameStatus
import pygame

SCREEN_SIZE = (1280, 720)


class PygameView(View):

    screen: pygame.Surface

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(SCREEN_SIZE)
        self._needs_redraw = True
        self._current_display = None
        self._current_args = None

    def _make_background(self):
        self.screen.fill("white")

    def display_main_menu(self, err_msg: str):
        """
        Displays the main menu!
        """
        # Create a background
        background = pygame.Surface(self.screen.get_size())
        background = background.convert()
        background.fill(pygame.Color("white"))

        # Create and write some text!
        title_font = pygame.font.Font(None, 48)
        subtitle_font = pygame.font.Font(None, 30)
        title = title_font.render("Mu-Torere", False, pygame.Color("black"))
        subtitle = subtitle_font.render(
            "A game of strategy and wit and stuff like that",
            True,
            pygame.Color("black"),
        )

        title_pos = title.get_rect()
        title_pos.centerx = background.get_rect().centerx
        subtitle_pos = subtitle.get_rect()
        subtitle_pos.centerx = background.get_rect().centerx
        subtitle_pos.centery = background.get_rect().top + title.get_rect().size[1]

        # Put them on the background and the background on the screen
        background.blit(title, title_pos)
        background.blit(subtitle, subtitle_pos)
        self.screen.blit(background, (0, 0))
        pygame.display.flip()

    def display_rules(self):
        pass

    def display_quit_page(self):
        pass

    def display_game_page(self, err_msg: str, winning_player: int, game_data: GameDTO):
        pass

    def display_save_status(self, status):
        pass

    def display_victory_page(self, err_msg, game_status, game_data):
        pass

    def get_next_action(self) -> str | None:
        # If exit, return a special exit action and have the controller sys.exit()
        pass

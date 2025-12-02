import pygame

from dto.GameDTO import GameDTO
from view.Action import Action
from view.gui.Button import Button
from view.gui.GUIPage import GUIPage
from view.gui.MainMenuGUI import MainMenuGUI
from view.gui.RulesPageGUI import RulesPageGUI
from view.gui.GamePageGUI import GamePageGUI
from view.gui.QuitGUI import QuitGUI
from view.gui.SaveConfirmationGUI import SaveConfirmationGUI
from view.View import View
from model.GameStatus import GameStatus

SCREEN_SIZE = (1280, 720)


class PygameView(View):

    screen: pygame.Surface
    active_buttons: list[Button]
    current_gui: GUIPage

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(SCREEN_SIZE)

    def display_main_menu(self, err_msg: str):
        """
        Displays the main menu!
        """
        self.current_gui = MainMenuGUI(self.screen)
        self.current_gui.display()

    def display_rules(self):
        """
        Displays the rules!
        """
        self.current_gui = RulesPageGUI(self.screen)
        self.current_gui.display()

    def display_quit_page(self):
        self.current_gui = QuitGUI(self.screen)
        self.current_gui.display()

    def display_game_page(self, err_msg: str, game_data: GameDTO):
        self.current_gui = GamePageGUI(self.screen, game_data)
        self.current_gui.display()

    def display_save_status(self, status):
        self.current_gui = SaveConfirmationGUI(self.screen, status)
        self.current_gui.display()

    def display_victory_page(self, err_msg, game_data):
        self.current_gui = GamePageGUI(self.screen, game_data)
        self.current_gui.display()

    def get_next_action(self) -> Action | None:
        return self.current_gui.check_for_action()

    def redraw_if_needed(self):
        self.current_gui.redraw_if_needed()

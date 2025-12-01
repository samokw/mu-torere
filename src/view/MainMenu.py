from view.BasePage import BasePage
from view.non_blocking_input import non_blocking_input


class MainMenu(BasePage):
    main_menu_string = """Welcome to Mu Torere
        [S] Start Game
        [L] Load Game
        [I] Instructions
        [E] Exit
    Input: """

    def display_page(self, page_info: str):

        if page_info is not None:
            print(page_info)

        print(MainMenu.main_menu_string)

    def get_input(self):
        retrieved_input = non_blocking_input()
        return retrieved_input

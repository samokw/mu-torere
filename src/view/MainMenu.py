from view.BasePage import BasePage
from model.Game import Game


class MainMenu(BasePage):
    main_menu_string = """Welcome to Mu Torere
        [S] Start Game
        [L] Load Game
        [I] Instructions
        [E] Exit"""
    
    # def display_page(self, page_info: tuple[str, Game]):
    def display_page(self, page_info):
        err_msg = page_info[0]
        
        if err_msg is not None:
            print(err_msg)

        print(MainMenu.main_menu_string)

    def get_input(self):
        retrieved_input = input("Input: ")
        return retrieved_input

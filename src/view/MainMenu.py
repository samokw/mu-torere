from view.BasePage import BasePage


class MainMenu(BasePage):
    main_menu_string = """Welcome to Mu Torere
        [S] Start Game
        [L] Load Game
        [I] Instructions
        [E] Exit"""
    
    def display_page(self, page_info: str):
        
        if page_info is not None:
            print(page_info)

        print(MainMenu.main_menu_string)

    def get_input(self):
        retrieved_input = input("Input: ")
        return retrieved_input

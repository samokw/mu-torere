from view.BasePage import BasePage


class GamePage(BasePage):

    def display_page(self, page_info):
        print("Game page!")
        print("Page Info:", page_info)

    def get_input(self):
        retrieved_input = input("Game Page Input:")
        return retrieved_input

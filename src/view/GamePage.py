from BasePage import BasePage


class GamePage(BasePage):

    def display_page(page_info):
        print("Game page!")

    def get_input():
        retrieved_input = input("Input:")
        return retrieved_input

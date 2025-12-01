from view.BasePage import BasePage
from view.non_blocking_input import non_blocking_input


class QuitPage(BasePage):

    def display_page(self, page_info):
        self.print_screen_clear()
        print("Exiting Game")
        print("Would you like to save?")
        print("[Y] Yes")
        print("[N] No")
        print("Input: ", end="")

    def get_input(self):
        return non_blocking_input()

    def print_save_status(self, status: bool):
        if status:
            print("Saved successfully!")
        else:
            print("Save failed! Exiting.")

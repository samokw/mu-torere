from view.BasePage import BasePage


class QuitPage(BasePage):

    def display_page(self, page_info):
        self.print_screen_clear()
        print("Exiting Game")
        print("Would you like to save?")
        print("[Y] Yes")
        print("[N] No")

    def get_input(self):
        return input("Input: ")

    def print_save_status(self, status: bool):
        if status:
            print("Saved successfully!")
        else:
            print("Save failed! Exiting.")

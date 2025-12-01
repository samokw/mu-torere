from view.BasePage import BasePage
from view.non_blocking_input import non_blocking_input


class RulesPage(BasePage):
    rules_string = """\n\nInstructions:

Mu Torere - Players take turns moving their pieces to empty adjacent slots or the 
middle if flanked by an enemy piece. To win the enemy must have no availble moves.\n
How to play - Select piece owned by you with a valid move available by entering piece number\n\n

Press Enter to continue."""

    def display_page(self, page_info):
        print(RulesPage.rules_string)

    def get_input(self):
        return non_blocking_input()

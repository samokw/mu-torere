from controller.BaseController import BaseController
from view.RulesPage import RulesPage
from view.View import View


class RuleController(BaseController):
    def __init__(self, game):
        self.game = game

    def run(self, views: list[View]):
        for view in views:
            view.display_rules()

        # Waits until given input to continue
        self.wait_for_next_action(views)

        # Returns None to indicate no next controller, return to previous
        return None

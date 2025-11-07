from controller.BaseController import BaseController
from view.RulesPage import RulesPage


class RuleController(BaseController):
    def __init__(self, game):
        self.game = game

    def run(self):
        page = RulesPage()
        page.display_page(None)

        next_controller = None
        return next_controller

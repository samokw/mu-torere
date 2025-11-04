from controller.BaseController import BaseController
from view.RulesPage import RulesPage


class RuleController(BaseController):
    def run(game):
        page = RulesPage()
        page.display_page()
        
        next_controller = None
        return next_controller


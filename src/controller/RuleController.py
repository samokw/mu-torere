from controller.BaseController import BaseController
from view.RulesPage import RulesPage


class RuleController(BaseController):
    def __init__(self, game):
        pass
    
    def run(self, game):
        page = RulesPage()
        page.display_page(None)
        
        next_controller = None
        return next_controller


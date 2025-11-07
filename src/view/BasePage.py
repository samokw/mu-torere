from abc import ABC, abstractmethod


class BasePage(ABC):

    @abstractmethod
    def display_page(self, page_info):
        pass

    @abstractmethod
    def get_input(self) -> str:
        pass

    def print_screen_clear(self):
        print("\033[2J")

from abc import ABC, abstractmethod
from typing import Any


class BasePage(ABC):

    @abstractmethod
    def display_page(self, page_info: Any):
        pass

    @abstractmethod
    def get_input(self) -> str:
        pass

    def print_screen_clear(self):
        print("\033[2J")

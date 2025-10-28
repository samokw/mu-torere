from abc import ABC, abstractmethod


class BasePage(ABC):

    @abstractmethod
    def display_page(page_info):
        pass

    @abstractmethod
    def get_input() -> str:
        pass

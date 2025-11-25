from abc import ABC, abstractmethod
from view.View import View
import time

INPUT_POLL_DELAY_SECONDS = 0.1


class BaseController(ABC):

    @abstractmethod
    def run(self, views: list[View]) -> "BaseController":
        pass

    def wait_for_next_action(self, views: list[View]) -> str:
        retrieved_input = None
        while not retrieved_input:
            for view in views:
                retrieved_input = view.get_next_action()
            time.sleep(INPUT_POLL_DELAY_SECONDS)

        return retrieved_input

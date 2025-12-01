import time
from abc import ABC, abstractmethod

from view.Action import Action
from view.View import View

INPUT_POLL_DELAY_SECONDS = 1.0 / 30.0


class BaseController(ABC):

    @abstractmethod
    def run(self, views: list[View]) -> "BaseController":
        pass

    def wait_for_next_action(self, views: list[View]) -> Action:
        retrieved_input = None
        while not retrieved_input:
            for view in views:
                view.redraw_if_needed()
                retrieved_input = view.get_next_action()
                if retrieved_input:
                    break
            time.sleep(INPUT_POLL_DELAY_SECONDS)

        return retrieved_input

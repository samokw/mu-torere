from abc import ABC, abstractmethod
from model.Game import Game


class BaseController(ABC):

    @abstractmethod
    def run(self) -> "BaseController":
        pass

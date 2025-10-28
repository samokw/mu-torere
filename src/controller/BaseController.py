from abc import ABC, abstractmethod
from model.Game import Game


class BaseController(ABC):

    @abstractmethod
    def run(game: Game) -> "BaseController":
        pass

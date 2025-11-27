from abc import ABC, abstractmethod
import pygame


class Button(ABC):

    rect: pygame.Rect

    def __init__(self, pos: tuple[int, int], width: int, height: int):
        self.rect = pygame.Rect(pos[0], pos[1], width, height)

    def check_click_bounds(self, click_pos) -> bool:
        return self.rect.collidepoint(click_pos)

    def draw(self, screen: pygame.Surface):
        pygame.draw.rect(screen, pygame.Color("blue"), self.rect, border_radius=5)

    @abstractmethod
    def on_click(self):
        pass

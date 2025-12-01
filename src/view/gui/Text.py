import pygame
import pygame.freetype
from view.gui.TextInfo import TextInfo


class Text:

    rect: pygame.Rect

    def __init__(
        self,
        pos: tuple[int, int],
        text_info: TextInfo,
        text: str,
    ):
        self.pos = pos
        self.text_info = text_info
        self.text = text

    def draw(self, screen: pygame.Surface):

        text_surface, _ = pygame.freetype.SysFont(
            self.text_info.name, self.text_info.height, self.text_info.bold
        ).render(
            self.text,
            self.text_info.fg_colour,
            self.text_info.bg_colour,
            size=self.text_info.height,
        )
        text_rect = text_surface.get_rect()
        text_rect.center = self.pos
        screen.blit(text_surface, text_rect)

import pygame


class Text:

    rect: pygame.Rect

    def __init__(
        self,
        pos: tuple[int, int],
        height: int,
        text: str,
        colour: pygame.Color,
    ):
        self.pos = pos
        self.height = height
        self.text = text
        self.colour = colour

    def draw(self, screen: pygame.Surface):

        text_surface = pygame.font.Font(None, self.height).render(
            self.text, True, self.colour
        )
        text_rect = text_surface.get_rect()
        text_rect.center = self.pos
        screen.blit(text_surface, text_rect)

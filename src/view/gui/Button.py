from dataclasses import dataclass
import pygame


@dataclass
class ButtonInfo:
    text: str
    bg: pygame.Color
    fg: pygame.Color
    action: str


class Button:

    rect: pygame.Rect

    def __init__(
        self, pos: tuple[int, int], width: int, height: int, button_info: ButtonInfo
    ):
        self.pos = pos
        self.width = width
        self.height = height
        self.rect = pygame.Rect(pos[0], pos[1], width, height)
        self.rect.center = pos
        self.button_info = button_info

    def check_click_bounds(self, click_pos) -> bool:
        return self.rect.collidepoint(click_pos)

    def draw(self, screen: pygame.Surface):

        if self.rect.collidepoint(pygame.mouse.get_pos()):
            outline_rect = self.rect.copy()
            outline_rect.height += 10
            outline_rect.width += 10
            outline_rect.center = self.rect.center
            pygame.draw.rect(
                screen, pygame.Color(0, 221, 255), outline_rect, border_radius=10
            )

        else:
            outline_rect = self.rect.copy()
            outline_rect.height += 10
            outline_rect.width += 10
            outline_rect.center = self.rect.center
            surface = pygame.Surface((outline_rect.width, outline_rect.height))
            screen.blit(surface, outline_rect)

        pygame.draw.rect(screen, self.button_info.bg, self.rect, border_radius=5)
        text_surface = pygame.font.Font(None, self.height).render(
            self.button_info.text, True, self.button_info.fg
        )
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def on_click(self):
        return self.button_info.action

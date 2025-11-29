from dataclasses import dataclass

import pygame

from view.Action import Action


@dataclass
class ButtonInfo:
    text: str
    bg: pygame.Color
    fg: pygame.Color
    action: Action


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

        button_rect = self.rect
        if self.rect.collidepoint(pygame.mouse.get_pos()):
            button_rect = self.rect.copy()
            button_rect.height -= 10
            button_rect.width -= 10
            button_rect.center = self.rect.center
            pygame.draw.rect(
                screen, pygame.Color(0, 221, 255), self.rect, border_radius=10
            )

        pygame.draw.rect(screen, self.button_info.bg, button_rect, border_radius=10)
        text_surface = pygame.font.Font(None, self.height).render(
            self.button_info.text, True, self.button_info.fg
        )
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def on_click(self) -> Action | None:
        return self.button_info.action

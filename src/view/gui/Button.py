from dataclasses import dataclass

import pygame

from view.Action import Action
from view.gui.Text import Text
from view.gui.TextInfo import TextInfo
from view.gui.Theme import BUTTON_FONT

OUTLINE_WIDTH = 10
TEXT_HEIGHT_DECREASE = 10
BUTTON_BORDER_RADIUS = 10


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
            button_rect.height -= OUTLINE_WIDTH
            button_rect.width -= OUTLINE_WIDTH
            button_rect.center = self.rect.center
            pygame.draw.rect(
                screen,
                pygame.Color(0, 221, 255),
                self.rect,
                border_radius=BUTTON_BORDER_RADIUS,
            )

        pygame.draw.rect(
            screen, self.button_info.bg, button_rect, border_radius=BUTTON_BORDER_RADIUS
        )
        new_text = Text(
            self.rect.center,
            TextInfo(
                BUTTON_FONT,
                self.height - TEXT_HEIGHT_DECREASE,
                True,
                self.button_info.fg,
            ),
            self.button_info.text,
        )
        new_text.draw(screen)

    def on_click(self) -> Action | None:
        return self.button_info.action

from dataclasses import dataclass

import pygame

from view.Action import Action, ActionType
from utils.BoardPosition import BoardPosition


# @dataclass
# class SpaceInfo:
#     p1_color: pygame.Color # player colors might be stored in the BoardDisplay instead?
#     p2_color: pygame.Color
#     background: pygame.Color


class BoardSpace:

    rect: pygame.Rect

    def __init__(
        self, pos: tuple[int, int], board_position: BoardPosition, radius: int, color: pygame.Color
    ):
        self.pos = pos
        self.board_position = board_position
        self.radius = radius
        self.rect = pygame.Rect(pos[0], pos[1], radius, radius) # for now, a rect will be used to check for clicks
        self.rect.center = pos
        self.color = color
        # self.space_info = space_info

    def check_click_bounds(self, click_pos) -> bool:
        return self.rect.collidepoint(click_pos)

    def draw(self, fill_color: pygame.Color | None, screen: pygame.Surface):
        pygame.draw.circle(screen, self.color, self.pos, self.radius)
        
        # if this board space has a piece, fill the space with the corresponding color
        if fill_color is not None:
            fill_radius = self.radius - 1
            pygame.draw.circle(
                screen, fill_color, self.pos, fill_radius
            )

        

    def on_click(self) -> Action | None:
        return Action(ActionType.SELECT_PIECE, self.board_position)

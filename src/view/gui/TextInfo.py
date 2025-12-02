from dataclasses import dataclass

import pygame


@dataclass
class TextInfo:
    name: str
    height: int
    bold: bool = False
    fg_colour: pygame.Color = None
    bg_colour: pygame.Color = None

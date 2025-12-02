from enum import Enum
from pathlib import Path

import pygame

from view.gui.TextInfo import TextInfo


class TextSize(Enum):
    H1 = 64
    H2 = 48
    H3 = 40
    PARAGRAPH = 32


def get_font_path(name: str) -> Path:
    return Path(Path.cwd(), "fonts", name).absolute()


# Might need to change this to fit different OSes
DEFAULT_FONT = get_font_path("shantell_sans.ttf")
TITLE_FONT = get_font_path("seaweed_script.ttf")
BUTTON_FONT = get_font_path("shantell_sans.ttf")


class ThemeColours:
    DEFAULT_TEXT_COLOUR = pygame.Color("black")
    BUTTON_TEXT_COLOUR = pygame.Color("white")
    BACKGROUND_COLOUR = pygame.Color("white")
    RETURN_BUTTON_COLOUR = pygame.Color("indianred3")
    QUIT_BUTTON_COLOUR = pygame.Color("darkred")
    POSITIVE_BUTTON_COLOUR = pygame.Color("forestgreen")


class TextStyles:
    def header_1(
        fg_colour: pygame.Color = ThemeColours.DEFAULT_TEXT_COLOUR,
        bg_colour: pygame.Color = ThemeColours.BACKGROUND_COLOUR,
    ):
        return TextInfo(TITLE_FONT, TextSize.H1.value, True, fg_colour, bg_colour)

    def header_2(
        fg_colour: pygame.Color = ThemeColours.DEFAULT_TEXT_COLOUR,
        bg_colour: pygame.Color = ThemeColours.BACKGROUND_COLOUR,
    ):
        return TextInfo(DEFAULT_FONT, TextSize.H2.value, True, fg_colour, bg_colour)

    def header_3(
        fg_colour: pygame.Color = ThemeColours.DEFAULT_TEXT_COLOUR,
        bg_colour: pygame.Color = ThemeColours.BACKGROUND_COLOUR,
    ):
        return TextInfo(DEFAULT_FONT, TextSize.H3.value, False, fg_colour, bg_colour)

    def paragraph(
        fg_colour: pygame.Color = ThemeColours.DEFAULT_TEXT_COLOUR,
        bg_colour: pygame.Color = ThemeColours.BACKGROUND_COLOUR,
    ):
        return TextInfo(
            DEFAULT_FONT, TextSize.PARAGRAPH.value, False, fg_colour, bg_colour
        )

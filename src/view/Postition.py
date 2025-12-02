from enum import Enum


class Position(Enum):
    CENTER = 0
    TOP_RIGHT = 1
    RIGHT_TOP = 2
    RIGHT_BOTTOM = 3
    BOTTOM_RIGHT = 4
    BOTTOM_LEFT = 5
    LEFT_BOTTOM = 6
    LEFT_TOP = 7
    TOP_LEFT = 8

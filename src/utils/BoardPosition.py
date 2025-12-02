from enum import Enum


class BoardPosition(Enum):
    Middle = 0
    TopLeft = 1
    LeftTop = 2
    LeftBottom = 3
    BottomLeft = 4
    BottomRight = 5
    RightBottom = 6
    RightTop = 7
    TopRight = 8

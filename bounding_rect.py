from typing import Optional

class BoundingRect:
    def __init__(self, top: int = 0, left: int = 0, width: int = 0, height: int = 0):
        self.top = top
        self.left = left
        self.width = width
        self.height = height

    def getTop(self) -> int:
        return self.top

    def getLeft(self) -> int:
        return self.left

    def getRight(self) -> int:
        return self.left + self.width

    def getBottom(self) -> int:
        return self.top + self.height

    def getCenterX(self) -> int:
        return self.left + self.width // 2

    def getCenterY(self) -> int:
        return self.top + self.height // 2

    def getWidth(self) -> int:
        return self.width

    def getHeight(self) -> int:
        return self.height

    def setPosition(self, top: int, left: int) -> None:
        self.top = top
        self.left = left

    def setSize(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
class Gaze:
    def __init__(self, v: float = 0.0, h: float = 0.0):
        self.v = v
        self.h = h

    def getVertical(self) -> float:
        return self.v

    def getHorizontal(self) -> float:
        return self.h
from typing import Optional
from color_palette import ColorPalette
from gaze import Gaze
from expression import Expression

BatteryIconStatus = ("discharging", "charging", "invisible", "unknown")

class DrawContext:
    def __init__(self,
                 expression: Expression,
                 breath: float,
                 palette: ColorPalette,
                 gaze: Gaze,
                 eyeOpenRatio: float,
                 mouthOpenRatio: float,
                 speechText: str,
                 rotation: float = 0.0,
                 scale: float = 1.0,
                 colorDepth: int = 1,
                 batteryIconStatus: str = "invisible",
                 batteryLevel: int = 0,
                 speechFont = None,
                 eyeType: int = 0,
                 eyeblowType: int = 0,
                 mouthType: int = 0):
        self.expression = expression
        self.breath = breath
        self.eyeOpenRatio = eyeOpenRatio
        self.mouthOpenRatio = mouthOpenRatio
        self.gaze = gaze
        self.palette = palette
        self.speechText = speechText
        self.rotation = rotation
        self.scale = scale
        self.colorDepth = colorDepth
        self.batteryIconStatus = batteryIconStatus
        self.batteryLevel = batteryLevel
        self.speechFont = speechFont
        self.eyeType = eyeType
        self.eyeblowType = eyeblowType
        self.mouthType = mouthType

    def getExpression(self):
        return self.expression

    def getBreath(self):
        return self.breath

    def getEyeOpenRatio(self):
        return self.eyeOpenRatio

    def getMouthOpenRatio(self):
        return self.mouthOpenRatio

    def getScale(self):
        return self.scale

    def getRotation(self):
        return self.rotation

    def getGaze(self):
        return self.gaze

    def getColorPalette(self):
        return self.palette

    def getspeechText(self):
        return self.speechText

    def getColorDepth(self):
        return self.colorDepth

    def getBatteryIconStatus(self):
        return self.batteryIconStatus

    def getBatteryLevel(self):
        return self.batteryLevel

    def getSpeechFont(self):
        return self.speechFont

    def getEyeType(self):
        return self.eyeType

    def getEyeBlowType(self):
        return self.eyeblowType

    def getMouthType(self):
        return self.mouthType
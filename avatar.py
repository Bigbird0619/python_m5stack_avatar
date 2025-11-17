import threading
import time
import random
from typing import Optional, Callable
from face import Face
from draw_context import DrawContext
from color_palette import ColorPalette
from expression import Expression
from gaze import Gaze

class Avatar:
    def __init__(self, face: Optional[Face] = None):
        self.face = face or Face()
        self._isDrawing = False
        self.expression = Expression.Neutral
        self.breath = 0.0
        self.eyeOpenRatio = 1.0
        self.mouthOpenRatio = 0.0
        self.gazeV = 0.0
        self.gazeH = 0.0
        self.rotation = 0.0
        self.scale = 1.0
        self.palette = ColorPalette()
        self.speechText = ""
        self.colorDepth = 1
        self.batteryIconStatus = "invisible"
        self.batteryLevel = 0
        self.speechFont = None
        self.eyeType = 0
        self.eyeblowType = 0
        self.mouthType = 0

        self._draw_thread: Optional[threading.Thread] = None
        self._facial_thread: Optional[threading.Thread] = None
        self._stop_event = threading.Event()
        self.frame_callback: Optional[Callable] = None  # callback(frame_image) on each draw

    def setFace(self, face: Face):
        self.face = face

    def getFace(self) -> Face:
        return self.face

    def start(self, colorDepth: int = 1):
        if self._isDrawing:
            return
        self._isDrawing = True
        self.colorDepth = colorDepth
        self._stop_event.clear()
        self._draw_thread = threading.Thread(target=self._draw_loop, daemon=True)
        self._facial_thread = threading.Thread(target=self._facial_loop, daemon=True)
        self._draw_thread.start()
        self._facial_thread.start()

    def stop(self):
        self._isDrawing = False
        self._stop_event.set()
        if self._draw_thread:
            self._draw_thread.join(timeout=0.1)
        if self._facial_thread:
            self._facial_thread.join(timeout=0.1)

    def _draw_loop(self):
        while not self._stop_event.is_set():
            frame = self.draw()
            if self.frame_callback:
                try:
                    self.frame_callback(frame)
                except Exception:
                    pass
            time.sleep(0.01)

    def _facial_loop(self):
        # simple random saccade/blink/breath simulation
        saccade_interval = 1.0
        blink_interval = 1.0
        last_saccade = time.time()
        last_blink = time.time()
        eye_open = True
        c = 0
        while not self._stop_event.is_set():
            now = time.time()
            if (now - last_saccade) > saccade_interval:
                self.gazeV = random.uniform(-1.0, 1.0)
                self.gazeH = random.uniform(-1.0, 1.0)
                saccade_interval = 0.5 + 0.1 * random.randint(0, 20)
                last_saccade = now
            if (now - last_blink) > blink_interval:
                if eye_open:
                    self.eyeOpenRatio = 1
                    blink_interval = 2.5 + 0.1 * random.randint(0, 20)
                else:
                    self.eyeOpenRatio = 0
                    blink_interval = 0.3 + 0.01 * random.randint(0, 20)
                eye_open = not eye_open
                last_blink = now
            c = (c + 1) % 100
            import math
            self.breath = math.sin(c * 2 * math.pi / 100.0)
            time.sleep(0.033)

    def draw(self):
        # create DrawContext and ask face to render a PIL image
        g = Gaze(self.gazeV, self.gazeH)
        ctx = DrawContext(self.expression, self.breath, self.palette, g,
                          self.eyeOpenRatio, self.mouthOpenRatio,
                          self.speechText, self.rotation, self.scale,
                          self.colorDepth, self.batteryIconStatus, self.batteryLevel,
                          self.speechFont, self.eyeType, self.eyeblowType, self.mouthType)
        frame = self.face.draw(ctx)
        return frame

    def setExpression(self, expression: Expression):
        self.expression = expression

    def setBreath(self, breath: float):
        self.breath = breath

    def setRotation(self, radian: float):
        self.rotation = radian

    def setScale(self, scale: float):
        self.scale = scale

    def setPosition(self, top: int, left: int):
        self.face.getBoundingRect().setPosition(top, left)

    def setColorPalette(self, cp):
        self.palette = cp

    def setMouthOpenRatio(self, ratio: float):
        self.mouthOpenRatio = ratio

    def setEyeOpenRatio(self, ratio: float):
        self.eyeOpenRatio = ratio

    def setGaze(self, vertical: float, horizontal: float):
        self.gazeV = vertical
        self.gazeH = horizontal

    def getGaze(self):
        return (self.gazeV, self.gazeH)

    def setSpeechText(self, text: str):
        self.speechText = text

    def setSpeechFont(self, font):
        self.speechFont = font

    def setBatteryIcon(self, batteryIcon: bool):
        self.batteryIconStatus = "invisible" if not batteryIcon else "unknown"

    def setBatteryStatus(self, isCharging: bool, level: int):
        if self.batteryIconStatus != "invisible":
            self.batteryIconStatus = "charging" if isCharging else "discharging"
            self.batteryLevel = level

    def setEyeType(self, eyeType: int):
        self.eyeType = eyeType

    def setEyeBlowType(self, eyeblowType: int):
        self.eyeblowType = eyeblowType

    def setMouthType(self, mouthType: int):
        self.mouthType = mouthType
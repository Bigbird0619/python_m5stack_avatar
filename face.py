from PIL import Image
from bounding_rect import BoundingRect
from draw_context import DrawContext
from mouth import Mouth
from eye import Eye
from eyeblow import Eyeblow
from balloon import Balloon
from effect import Effect
from battery_icon import BatteryIcon
from typing import Optional
from math import floor

class Face:
    def __init__(self,
                 mouth: Mouth = None,
                 mouthPos: BoundingRect = None,
                 eyeR = None,
                 eyeRPos: BoundingRect = None,
                 eyeL = None,
                 eyeLPos: BoundingRect = None,
                 eyeblowR = None,
                 eyeblowRPos: BoundingRect = None,
                 eyeblowL = None,
                 eyeblowLPos: BoundingRect = None,
                 boundingRect: BoundingRect = None):
        # default parts if not supplied
        self.mouth = mouth or Mouth(50, 90, 4, 60)
        self.mouthPos = mouthPos or BoundingRect(148, 163)
        self.eyeR = eyeR or Eye(8, False)
        self.eyeRPos = eyeRPos or BoundingRect(93, 90)
        self.eyeL = eyeL or Eye(8, True)
        self.eyeLPos = eyeLPos or BoundingRect(96, 230)
        self.eyeblowR = eyeblowR or Eyeblow(32, 0, False)
        self.eyeblowRPos = eyeblowRPos or BoundingRect(67, 96)
        self.eyeblowL = eyeblowL or Eyeblow(32, 0, True)
        self.eyeblowLPos = eyeblowLPos or BoundingRect(72, 230)
        self.boundingRect = boundingRect or BoundingRect(0, 0, 320, 240)
        # helpers
        self.balloon = Balloon()
        self.effect = Effect()
        self.battery = BatteryIcon()
        # temporary buffer caching (for performance you may reuse)
        self._buffer_image: Optional[Image.Image] = None

    def getMouth(self):
        return self.mouth

    def getBoundingRect(self):
        return self.boundingRect

    def setLeftEye(self, eye):
        self.eyeL = eye

    def setRightEye(self, eye):
        self.eyeR = eye

    def setMouth(self, mouth):
        self.mouth = mouth

    def draw(self, ctx: DrawContext):
        # create an image representing the face sprite
        w = self.boundingRect.getWidth()
        h = self.boundingRect.getHeight()
        if w <= 0 or h <= 0:
            raise ValueError("BoundingRect must have positive size")

        # create base image (RGB)
        palette = ctx.getColorPalette()
        bg = palette.get("background")
        if isinstance(bg, tuple):
            base_color = bg
        else:
            base_color = (0, 0, 0)

        sprite = Image.new("RGB", (w, h), base_color)

        breath = min(1.0, ctx.getBreath())

        # draw parts into sprite
        rect = BoundingRect(self.mouthPos.getTop(), self.mouthPos.getLeft(), self.mouthPos.getWidth(), self.mouthPos.getHeight())
        rect.setPosition(int(rect.getTop() + breath * 3), rect.getLeft())
        self.mouth.draw(sprite, rect, ctx)

        rect = BoundingRect(self.eyeRPos.getTop(), self.eyeRPos.getLeft(), self.eyeRPos.getWidth(), self.eyeRPos.getHeight())
        rect.setPosition(int(rect.getTop() + breath * 3), rect.getLeft())
        self.eyeR.draw(sprite, rect, ctx)

        rect = BoundingRect(self.eyeLPos.getTop(), self.eyeLPos.getLeft(), self.eyeLPos.getWidth(), self.eyeLPos.getHeight())
        rect.setPosition(int(rect.getTop() + breath * 3), rect.getLeft())
        self.eyeL.draw(sprite, rect, ctx)

        rect = BoundingRect(self.eyeblowRPos.getTop(), self.eyeblowRPos.getLeft(), self.eyeblowRPos.getWidth(), self.eyeblowRPos.getHeight())
        rect.setPosition(int(rect.getTop() + breath * 3), rect.getLeft())
        self.eyeblowR.draw(sprite, rect, ctx)

        rect = BoundingRect(self.eyeblowLPos.getTop(), self.eyeblowLPos.getLeft(), self.eyeblowLPos.getWidth(), self.eyeblowLPos.getHeight())
        rect.setPosition(int(rect.getTop() + breath * 3), rect.getLeft())
        self.eyeblowL.draw(sprite, rect, ctx)

        # balloon / effect / battery
        self.balloon.draw(sprite, BoundingRect(), ctx)
        self.effect.draw(sprite, BoundingRect(), ctx)
        self.battery.draw(sprite, BoundingRect(), ctx)

        # apply rotation and scale
        scale = ctx.getScale()
        rotation = ctx.getRotation()
        if scale != 1.0:
            new_w = int(max(1, w * scale))
            new_h = int(max(1, h * scale))
            sprite = sprite.resize((new_w, new_h), resample=Image.BILINEAR)
        if rotation != 0.0:
            # rotation in degrees expected; incoming radians in original C++.
            from math import degrees
            sprite = sprite.rotate(degrees(rotation), resample=Image.BICUBIC, center=(sprite.width//2, sprite.height//2), expand=False)

        # The returned image is the "frame" that would be displayed at boundingRect position
        return sprite
from drawable import Drawable
from PIL import ImageDraw
from bounding_rect import BoundingRect
from draw_context import DrawContext

class Mouth(Drawable):
    def __init__(self, minWidth: int, maxWidth: int, minHeight: int, maxHeight: int):
        self.minWidth = minWidth
        self.maxWidth = maxWidth
        self.minHeight = minHeight
        self.maxHeight = maxHeight

    def draw(self, image, rect: BoundingRect, ctx: DrawContext):
        primary = ctx.getColorPalette().get("primary")
        pcol = primary if isinstance(primary, tuple) else (primary, primary, primary)
        breath = min(1.0, abs(ctx.getBreath()))
        openRatio = ctx.getMouthOpenRatio()
        h = int(self.minHeight + (self.maxHeight - self.minHeight) * openRatio)
        w = int(self.minWidth + (self.maxWidth - self.minWidth) * (1 - openRatio))
        x = rect.getLeft() - w // 2
        y = rect.getTop() - h // 2 + int(breath * 2)
        draw = ImageDraw.Draw(image)
        draw.rectangle([x, y, x + w, y + h], fill=pcol)
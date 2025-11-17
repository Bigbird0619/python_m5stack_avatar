from drawable import Drawable
from PIL import ImageDraw
from bounding_rect import BoundingRect
from draw_context import DrawContext

class Eyeblow(Drawable):
    def __init__(self, width: int, height: int, isLeft: bool):
        self.width = width
        self.height = height
        self.isLeft = isLeft

    def draw(self, image, rect: BoundingRect, ctx: DrawContext):
        draw = ImageDraw.Draw(image)
        exp = ctx.getExpression()
        x = rect.getLeft()
        y = rect.getTop()
        primary = ctx.getColorPalette().get("primary")
        pcol = primary if isinstance(primary, tuple) else (primary, primary, primary)

        if self.width == 0 or self.height == 0:
            return

        if exp.name in ("Angry", "Sad"):
            a = -1 if (self.isLeft ^ (exp.name == "Sad")) else 1
            dx = a * 3
            dy = a * 5
            x1 = x - self.width // 2
            x2 = x1 - dx
            x4 = x + self.width // 2
            x3 = x4 + dx
            y1 = y - self.height // 2 - dy
            y2 = y + self.height // 2 - dy
            y3 = y - self.height // 2 + dy
            y4 = y + self.height // 2 + dy
            draw.polygon([(x1, y1), (x2, y2), (x3, y3)], fill=pcol)
            draw.polygon([(x2, y2), (x3, y3), (x4, y4)], fill=pcol)
        else:
            x1 = x - self.width // 2
            y1 = y - self.height // 2
            if exp.name == "Happy":
                y1 -= 5
            draw.rectangle([x1, y1, x1 + self.width, y1 + self.height], fill=pcol)
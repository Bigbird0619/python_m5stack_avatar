from drawable import Drawable
from PIL import ImageDraw
from bounding_rect import BoundingRect
from draw_context import DrawContext
from math import floor

class Eye(Drawable):
    def __init__(self, r: int, isLeft: bool):
        self.r = r
        self.isLeft = isLeft

    def draw(self, image, rect: BoundingRect, ctx: DrawContext):
        draw = ImageDraw.Draw(image)
        exp = ctx.getExpression()
        x = rect.getCenterX()
        y = rect.getCenterY()
        g = ctx.getGaze()
        openRatio = ctx.getEyeOpenRatio()
        offsetX = int(g.getHorizontal() * 3)
        offsetY = int(g.getVertical() * 3)
        primary = ctx.getColorPalette().get("primary")
        background = ctx.getColorPalette().get("background")

        # Convert colors to RGB tuples if they're ints (compat)
        def to_rgb(c):
            return c if isinstance(c, tuple) else (c, c, c)

        pcol = to_rgb(primary)
        bcol = to_rgb(background)

        if openRatio > 0:
            # pupil / filled circle
            draw.ellipse([x - self.r + offsetX, y - self.r + offsetY,
                          x + self.r + offsetX, y + self.r + offsetY],
                         fill=pcol)
            # expression-specific overlays
            if exp.name in ("Angry", "Sad"):
                # triangle cutout using background color
                x0 = x + offsetX - self.r
                y0 = y + offsetY - self.r
                x1 = x0 + self.r * 2
                y1 = y0
                x2 = x0 if (not self.isLeft) != (exp.name == "Sad") else x1
                y2 = y0 + self.r
                draw.polygon([(x0, y0), (x1, y1), (x2, y2)], fill=bcol)
            if exp.name in ("Happy", "Sleepy"):
                x0 = x + offsetX - self.r
                y0 = y + offsetY - self.r
                w = int(self.r * 2 + 4)
                h = int(self.r + 2)
                if exp.name == "Happy":
                    y0 += self.r
                    # small circle to create "shine"
                    s = int(self.r / 1.5)
                    draw.ellipse([x - s + offsetX, y - s + offsetY, x + s + offsetX, y + s + offsetY], fill=bcol)
                draw.rectangle([x0, y0, x0 + w, y0 + h], fill=bcol)
        else:
            x1 = x - self.r + offsetX
            y1 = y - 2 + offsetY
            w = self.r * 2
            h = 4
            draw.rectangle([x1, y1, x1 + w, y1 + h], fill=pcol)
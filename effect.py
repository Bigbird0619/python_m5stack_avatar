from drawable import Drawable
from PIL import ImageDraw
from bounding_rect import BoundingRect
from draw_context import DrawContext
from math import sqrt, floor

class Effect(Drawable):
    def _drawBubbleMark(self, draw: ImageDraw.Draw, x, y, r, color, offset=0):
        rr = int(r + floor(r * 0.2 * offset))
        draw.ellipse([x - rr, y - rr, x + rr, y + rr], outline=color)
        r2 = rr // 4
        draw.ellipse([x - rr//4 - r2, y - rr//4 - r2, x - rr//4 + r2, y - rr//4 + r2], outline=color)

    def _drawSweatMark(self, draw: ImageDraw.Draw, x, y, r, color, offset=0):
        y = int(y + floor(5 * offset))
        rr = int(r + floor(r * 0.2 * offset))
        draw.ellipse([x - rr, y - rr, x + rr, y + rr], fill=color)
        a = int((sqrt(3) * rr) / 2)
        draw.polygon([(x, y - rr * 2), (x - a, y - rr // 2), (x + a, y - rr // 2)], fill=color)

    def _drawChillMark(self, draw: ImageDraw.Draw, x, y, r, color, offset=0):
        h = int(r + abs(r * 0.2 * offset))
        draw.rectangle([x - (r // 2), y, x - (r // 2) + 3, y + h // 2], fill=color)
        draw.rectangle([x, y, x + 3, y + h * 3 // 4], fill=color)
        draw.rectangle([x + (r // 2), y, x + (r // 2) + 3, y + h], fill=color)

    def _drawAngerMark(self, draw: ImageDraw.Draw, x, y, r, color, bColor, offset=0):
        rr = int(r + abs(r * 0.4 * offset))
        draw.rectangle([x - (rr // 3), y - rr, x - (rr // 3) + (rr * 2) // 3, y + rr], fill=color)
        draw.rectangle([x - rr, y - (rr // 3), x - rr + rr*2, y - (rr // 3) + (rr * 2) // 3], fill=color)
        draw.rectangle([x - (rr // 3) + 2, y - rr, x - (rr // 3) + 2 + ((rr * 2) // 3) - 4, y + rr], fill=bColor)
        draw.rectangle([x - rr, y - (rr // 3) + 2, x - rr + rr*2, y - (rr // 3) + 2 + ((rr * 2) // 3) - 4], fill=bColor)

    def _drawHeartMark(self, draw: ImageDraw.Draw, x, y, r, color, offset=0):
        rr = int(r + floor(r * 0.4 * offset))
        draw.ellipse([x - rr, y - rr, x - rr + rr, y], fill=color)
        draw.ellipse([x, y - rr, x + rr, y], fill=color)
        a = (sqrt(2) * rr) / 4.0
        # two triangles to approximate
        draw.polygon([(x, y), (x - rr//2 - a, y + a), (x + rr//2 + a, y + a)], fill=color)
        draw.polygon([(x, y + (rr // 2) + 2 * a), (x - rr//2 - a, y + a), (x + rr//2 + a, y + a)], fill=color)

    def draw(self, image, rect: BoundingRect, ctx: DrawContext):
        draw = ImageDraw.Draw(image)
        primary = ctx.getColorPalette().get("primary")
        bg = ctx.getColorPalette().get("background")
        offset = ctx.getBreath()
        exp = ctx.getExpression()
        if exp.name == "Doubt":
            self._drawSweatMark(draw, 290, 110, 7, primary, -offset)
        elif exp.name == "Angry":
            self._drawAngerMark(draw, 280, 50, 12, primary, bg, offset)
        elif exp.name == "Happy":
            self._drawHeartMark(draw, 280, 50, 12, primary, offset)
        elif exp.name == "Sad":
            self._drawChillMark(draw, 270, 0, 30, primary, offset)
        elif exp.name == "Sleepy":
            self._drawBubbleMark(draw, 290, 40, 10, primary, offset)
            self._drawBubbleMark(draw, 270, 52, 6, primary, -offset)
        # default: no-op
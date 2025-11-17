from drawable import Drawable
from PIL import ImageDraw
from bounding_rect import BoundingRect
from draw_context import DrawContext

class BatteryIcon(Drawable):
    def __init__(self):
        pass

    def _drawBatteryIcon(self, draw: ImageDraw.Draw, x, y, fgcolor, bgcolor, offset, status, batteryLevel):
        # body of battery
        draw.rectangle([x, y + 5, x + 5, y + 10], outline=fgcolor)
        draw.rectangle([x + 5, y, x + 35, y + 15], outline=fgcolor)
        battery_width = int(30 * (batteryLevel / 100.0))
        if battery_width > 0:
            draw.rectangle([x + 5 + 30 - battery_width, y, x + 5 + 30, y + 15], fill=fgcolor)
        if status == "charging":
            # draw simple lightning bolt
            draw.polygon([(x + 20, y), (x + 15, y + 8), (x + 20, y + 8)], fill=bgcolor)
            draw.polygon([(x + 18, y + 7), (x + 18, y + 15), (x + 23, y + 7)], fill=bgcolor)

    def draw(self, image, rect: BoundingRect, ctx: DrawContext):
        status = ctx.getBatteryIconStatus()
        if status != "invisible":
            primary = ctx.getColorPalette().get("primary")
            bg = ctx.getColorPalette().get("background")
            self._drawBatteryIcon(ImageDraw.Draw(image), 285, 5, primary, bg, -ctx.getBreath(), status, ctx.getBatteryLevel())
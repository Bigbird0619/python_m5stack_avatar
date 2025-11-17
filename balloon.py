from drawable import Drawable
from PIL import ImageDraw, ImageFont
from bounding_rect import BoundingRect
from draw_context import DrawContext

TEXT_HEIGHT = 8
TEXT_SIZE = 2
MIN_WIDTH = 40
cx = 240
cy = 220

class Balloon(Drawable):
    def __init__(self):
        super().__init__()

    def draw(self, image, rect: BoundingRect, drawContext: DrawContext):
        text = drawContext.getspeechText()
        if not text:
            return
        palette = drawContext.getColorPalette()
        primaryColor = palette.get("balloon_f")
        backgroundColor = palette.get("balloon_b")
        draw = ImageDraw.Draw(image)
        # Try to use a default font; user can supply drawContext.speechFont (PIL.ImageFont)
        font = drawContext.getSpeechFont() or ImageFont.load_default()
        # Measure text
        tw, th = draw.textsize(text, font=font)
        textWidth = max(MIN_WIDTH, tw)
        textHeight = TEXT_HEIGHT * TEXT_SIZE
        # big ellipse as balloon
        draw.ellipse([cx - 20 - (textWidth//2), cy - (textHeight), cx - 20 + (textWidth//2), cy + (textHeight)], fill=primaryColor)
        # triangle tail
        draw.polygon([(cx - 62, cy - 42), (cx - 8, cy - 10), (cx - 41, cy - 8)], fill=primaryColor)
        # inner ellipse
        draw.ellipse([cx - 20 - (textWidth//2) + 2, cy - (textHeight) + 2, cx - 20 + (textWidth//2) - 2, cy + (textHeight) - 2], fill=backgroundColor)
        draw.polygon([(cx - 60, cy - 40), (cx - 10, cy - 10), (cx - 40, cy - 10)], fill=backgroundColor)
        # draw text roughly centered
        draw.text((cx - textWidth/6 - 15, cy - textHeight/2), text, font=font, fill=primaryColor)
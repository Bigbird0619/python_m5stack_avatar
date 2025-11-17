from PIL.Image import Image
from bounding_rect import BoundingRect
from draw_context import DrawContext

class Drawable:
    def draw(self, image, rect: BoundingRect, drawContext: DrawContext):
        """
        Draw onto a PIL.Image (or any object accepted by child classes).
        This method should be overridden by subclasses.
        """
        raise NotImplementedError("draw must be implemented by subclasses")
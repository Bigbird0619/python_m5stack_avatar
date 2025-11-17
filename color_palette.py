from typing import Dict

COLOR_PRIMARY = "primary"
COLOR_SECONDARY = "secondary"
COLOR_BACKGROUND = "background"
COLOR_BALLOON_FOREGROUND = "balloon_f"
COLOR_BALLOON_BACKGROUND = "balloon_b"

class ColorPalette:
    def __init__(self):
        # default palette (RGB tuples)
        self.colors: Dict[str, tuple] = {
            COLOR_PRIMARY: (255, 255, 255),  # white
            COLOR_SECONDARY: (0, 0, 0),      # black
            COLOR_BACKGROUND: (0, 0, 0),
            COLOR_BALLOON_FOREGROUND: (0, 0, 0),
            COLOR_BALLOON_BACKGROUND: (255, 255, 255),
        }

    def get(self, key: str):
        return self.colors.get(key, (0, 0, 0))

    def set(self, key: str, value):
        self.colors[key] = value

    def clear(self):
        self.colors.clear()
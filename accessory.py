# Placeholder for Accessory functionality that exists in the C++ codebase.
# The original Accessory.h was a TODO/empty header. This module provides
# a minimal placeholder class to be extended in the future.

class Accessory:
    def __init__(self, name: str = ""):
        self.name = name

    def draw(self, image, rect, ctx):
        # Override in subclasses to draw accessory graphics
        pass
from enum import auto, Enum


class RenderOrder(Enum):
    CORPSE = auto() # auto assigns incrementing integer values automatically, so we don’t need to retype them if we add more values later on
    ITEM = auto()
    ACTOR = auto()
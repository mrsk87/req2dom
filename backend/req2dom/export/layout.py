"""Decides where each class goes. The preview and the draw.io file use the same positions."""

import math
from itertools import combinations

from pydantic import BaseModel

from ..domain.model import DomainClass, DomainModel

WIDTH = 200
HEADER_HEIGHT = 30
ROW_HEIGHT = 26
_GAP = 50
_MARGIN = 40
_MIN_RADIUS = (170, 90)
_GROWTH = 1.12
_MAX_ATTEMPTS = 20
_SAMPLES_PER_LINE = 40


class Box(BaseModel):
    x: int
    y: int
    width: int = WIDTH
    height: int

    @property
    def center(self) -> tuple[float, float]:
        return self.x + self.width / 2, self.y + self.height / 2

    def contains(self, point: tuple[float, float]) -> bool:
        x, y = point
        return self.x <= x <= self.x + self.width and self.y <= y <= self.y + self.height


Layout = dict[str, Box]


def create_layout(model: DomainModel) -> Layout:
    """Put the classes on an ellipse that grows until nothing overlaps.

    On a grid, the line between two classes can pass behind a third one and look like a different relationship.
    """
    if not model.classes:
        return {}
    layout: Layout = {}
    for attempt in range(_MAX_ATTEMPTS):
        layout = _place_on_ellipse(model.classes, scale=_GROWTH**attempt)
        if not _has_overlaps(layout) and not _has_misleading_lines(model, layout):
            break
    return _move_to_origin(layout)


def class_height(domain_class: DomainClass) -> int:
    return HEADER_HEIGHT + ROW_HEIGHT * max(len(domain_class.attributes), 1)


def _place_on_ellipse(classes: list[DomainClass], scale: float) -> Layout:
    if len(classes) == 1:
        return {classes[0].name: Box(x=0, y=0, height=class_height(classes[0]))}
    radius_x, radius_y = (radius * scale for radius in _MIN_RADIUS)
    layout = {}
    for index, item in enumerate(classes):
        angle = 2 * math.pi * index / len(classes) - math.pi  # the first class is on the left
        height = class_height(item)
        x = radius_x * math.cos(angle) - WIDTH / 2
        y = radius_y * math.sin(angle) - height / 2
        layout[item.name] = Box(x=round(x), y=round(y), height=height)
    return layout


def _has_overlaps(layout: Layout) -> bool:
    return any(
        first.x < second.x + second.width + _GAP
        and second.x < first.x + first.width + _GAP
        and first.y < second.y + second.height + _GAP
        and second.y < first.y + first.height + _GAP
        for first, second in combinations(layout.values(), 2)
    )


def _has_misleading_lines(model: DomainModel, layout: Layout) -> bool:
    lines = [(item.name, relationship.target) for item in model.classes for relationship in item.relationships]
    return any(_crosses_another_box(source, target, layout) for source, target in lines if target in layout)


def _crosses_another_box(source: str, target: str, layout: Layout) -> bool:
    (x1, y1), (x2, y2) = layout[source].center, layout[target].center
    steps = (step / _SAMPLES_PER_LINE for step in range(_SAMPLES_PER_LINE + 1))
    points = [(x1 + (x2 - x1) * step, y1 + (y2 - y1) * step) for step in steps]
    others = [box for name, box in layout.items() if name not in {source, target}]
    return any(box.contains(point) for box in others for point in points)


def _move_to_origin(layout: Layout) -> Layout:
    left = min(box.x for box in layout.values()) - _MARGIN
    top = min(box.y for box in layout.values()) - _MARGIN
    return {name: Box(x=box.x - left, y=box.y - top, height=box.height) for name, box in layout.items()}

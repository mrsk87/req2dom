from itertools import combinations

import pytest

from req2dom.domain.model import Attribute, DomainClass, DomainModel, Relationship
from req2dom.export.layout import create_layout


def connected_model(size: int) -> DomainModel:
    """Every class is related to every other one, which is the hardest case."""
    names = [f"C{index}" for index in range(size)]
    return DomainModel(
        classes=[
            DomainClass(
                name=name,
                attributes=[Attribute(name=f"campo{row}") for row in range(index % 5 + 1)],
                relationships=[Relationship(target=target) for target in names[index + 1 :]],
            )
            for index, name in enumerate(names)
        ]
    )


@pytest.mark.parametrize("size", range(1, 9))
def test_no_overlaps_and_no_lines_behind_other_classes(size):
    model = connected_model(size)
    layout = create_layout(model)

    for first, second in combinations(layout.values(), 2):
        assert (
            first.x + first.width <= second.x
            or second.x + second.width <= first.x
            or (first.y + first.height <= second.y or second.y + second.height <= first.y)
        )
    for (source, first), (target, second) in combinations(layout.items(), 2):
        others = [box for name, box in layout.items() if name not in {source, target}]
        middle = ((first.center[0] + second.center[0]) / 2, (first.center[1] + second.center[1]) / 2)
        assert not any(box.contains(middle) for box in others)


def test_empty_model_and_origin():
    assert create_layout(DomainModel()) == {}
    layout = create_layout(connected_model(5))
    assert min(box.x for box in layout.values()) == min(box.y for box in layout.values()) == 40

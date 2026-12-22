"""Pure operations on domain models. None of them changes its arguments."""

from collections.abc import Callable, Iterable
from typing import TypeVar

from .model import Attribute, DomainClass, DomainModel

Item = TypeVar("Item")


def _unique(items: Iterable[Item], key: Callable[[Item], object]) -> list[Item]:
    """Keep the first item for each key, in the original order."""
    first_by_key: dict[object, Item] = {}
    for item in items:
        first_by_key.setdefault(key(item), item)
    return list(first_by_key.values())


def _merge_classes(first: DomainClass, second: DomainClass) -> DomainClass:
    return DomainClass(
        name=first.name,
        attributes=_unique([*first.attributes, *second.attributes], key=lambda item: item.name.lower()),
        relationships=_unique([*first.relationships, *second.relationships], key=lambda item: item.target.lower()),
    )


def merge(primary: DomainModel, secondary: DomainModel) -> DomainModel:
    """Join two models. When both describe the same thing, the primary one wins."""
    merged: dict[str, DomainClass] = {}
    for domain_class in [*primary.classes, *secondary.classes]:
        key = domain_class.name.lower()
        merged[key] = _merge_classes(merged[key], domain_class) if key in merged else domain_class
    return DomainModel(classes=list(merged.values()))


def clean(model: DomainModel) -> DomainModel:
    """Remove duplicates and relationships to unknown classes, and make sure every class has an id."""
    without_duplicates = merge(model, DomainModel())
    names = {item.name.lower(): item.name for item in without_duplicates.classes}
    return DomainModel(classes=[_clean_class(item, names) for item in without_duplicates.classes])


def _clean_class(domain_class: DomainClass, names: dict[str, str]) -> DomainClass:
    attributes = [Attribute(name="id", type="Integer"), *domain_class.attributes]
    relationships = [
        item.model_copy(update={"target": names[item.target.lower()]})
        for item in domain_class.relationships
        if item.target.lower() in names
    ]
    return DomainClass(
        name=domain_class.name,
        attributes=_unique(attributes, key=lambda item: item.name.lower()),
        relationships=_unique(relationships, key=lambda item: item.target.lower()),
    )

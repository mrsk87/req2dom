"""Exports a domain model to the XML format of draw.io."""

import xml.etree.ElementTree as ET
from html import escape

from ..domain.model import DomainClass, DomainModel, Relationship, RelationshipType
from .layout import HEADER_HEIGHT, ROW_HEIGHT, WIDTH, Box, Layout

_CLASS_STYLE = (
    "swimlane;fontStyle=1;childLayout=stackLayout;horizontal=1;"
    f"startSize={HEADER_HEIGHT};resizeParent=1;collapsible=0;html=1;"
)
_ATTRIBUTE_STYLE = "text;align=left;verticalAlign=middle;spacingLeft=6;overflow=hidden;rotatable=0;html=1;"
_LABEL_STYLE = "edgeLabel;html=1;align=center;verticalAlign=middle;resizable=0;"
# In UML the diamond goes on the side of the whole, which is the source of the relationship.
_EDGE_STYLES = {
    RelationshipType.ASSOCIATION: "endArrow=none;",
    RelationshipType.AGGREGATION: "endArrow=none;startArrow=diamondThin;startFill=0;startSize=14;",
    RelationshipType.COMPOSITION: "endArrow=none;startArrow=diamondThin;startFill=1;startSize=14;",
    RelationshipType.INHERITANCE: "endArrow=block;endFill=0;endSize=14;",
    RelationshipType.DEPENDENCY: "endArrow=open;dashed=1;endSize=10;",
}


def to_drawio(model: DomainModel, layout: Layout) -> str:
    mxfile = ET.Element("mxfile", host="req2dom")
    diagram = ET.SubElement(mxfile, "diagram", id="domain-model", name="Domain Model")
    root = ET.SubElement(ET.SubElement(diagram, "mxGraphModel", grid="1", page="1"), "root")
    ET.SubElement(root, "mxCell", id="0")
    ET.SubElement(root, "mxCell", id="1", parent="0")

    class_ids = {item.name: f"class-{index}" for index, item in enumerate(model.classes)}
    for item in model.classes:
        _add_class(root, item, class_ids[item.name], layout[item.name])
    for item in model.classes:
        for relationship in item.relationships:
            if relationship.target in class_ids:
                _add_relationship(root, relationship, class_ids[item.name], class_ids[relationship.target])

    ET.indent(mxfile)
    return ET.tostring(mxfile, encoding="unicode")


def _add_cell(root: ET.Element, cell_id: str, value: str, style: str, parent: str, **extra: str) -> ET.Element:
    # draw.io renders values as HTML, so they are escaped before the XML escaping of ElementTree.
    attributes = {"id": cell_id, "value": escape(value), "style": style, "parent": parent, **extra}
    return ET.SubElement(root, "mxCell", attributes)


def _add_geometry(cell: ET.Element, **values: float) -> None:
    attributes = {name: str(value) for name, value in values.items()}
    ET.SubElement(cell, "mxGeometry", {**attributes, "as": "geometry"})


def _add_class(root: ET.Element, domain_class: DomainClass, class_id: str, box: Box) -> None:
    cell = _add_cell(root, class_id, domain_class.name, _CLASS_STYLE, "1", vertex="1")
    _add_geometry(cell, x=box.x, y=box.y, width=box.width, height=box.height)
    for index, attribute in enumerate(domain_class.attributes):
        text = f"{attribute.name}: {attribute.type}"
        row = _add_cell(root, f"{class_id}-{index}", text, _ATTRIBUTE_STYLE, class_id, vertex="1")
        _add_geometry(row, y=HEADER_HEIGHT + index * ROW_HEIGHT, width=WIDTH, height=ROW_HEIGHT)


def _add_relationship(root: ET.Element, relationship: Relationship, source: str, target: str) -> None:
    edge_id = f"{source}-{target}"
    style = f"html=1;{_EDGE_STYLES[relationship.type]}"
    edge = _add_cell(root, edge_id, "", style, "1", edge="1", source=source, target=target)
    _add_geometry(edge, relative=1)

    if relationship.type in {RelationshipType.INHERITANCE, RelationshipType.DEPENDENCY}:
        return
    for side, text, x in (
        ("source", relationship.source_multiplicity, -0.8),
        ("target", relationship.target_multiplicity, 0.8),
    ):
        label = _add_cell(root, f"{edge_id}-{side}", text, _LABEL_STYLE, edge_id, vertex="1", connectable="0")
        _add_geometry(label, x=x, relative=1)

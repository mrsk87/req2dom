import xml.etree.ElementTree as ET

from req2dom.domain.model import Attribute, DomainClass, DomainModel, Relationship, RelationshipType
from req2dom.domain.operations import clean, merge
from req2dom.export.drawio import to_drawio
from req2dom.export.layout import create_layout
from req2dom.export.plantuml import to_plantuml


def shop() -> DomainModel:
    order = DomainClass(
        name="Encomenda",
        attributes=[Attribute(name="data", type="Date")],
        relationships=[Relationship(target="Produto", type=RelationshipType.COMPOSITION)],
    )
    return DomainModel(classes=[order, DomainClass(name="Produto")])


def test_merge_keeps_the_primary_definition_and_adds_what_is_missing():
    secondary = DomainModel(
        classes=[
            DomainClass(name="encomenda", attributes=[Attribute(name="Data"), Attribute(name="estado")]),
            DomainClass(name="Cliente"),
        ]
    )
    merged = merge(shop(), secondary)
    assert [item.name for item in merged.classes] == ["Encomenda", "Produto", "Cliente"]
    assert [(item.name, item.type) for item in merged.classes[0].attributes] == [("data", "Date"), ("estado", "String")]


def test_clean_adds_ids_and_drops_relationships_to_unknown_classes():
    model = shop()
    model.classes[0].relationships += [Relationship(target="Fantasma"), Relationship(target="produto")]
    order, product = clean(model).classes
    assert order.attributes[0] == Attribute(name="id", type="Integer")
    assert [item.target for item in order.relationships] == ["Produto"]
    assert [item.name for item in product.attributes] == ["id"]


def drawio(model: DomainModel) -> ET.Element:
    return ET.fromstring(to_drawio(model, create_layout(model)))


def test_drawio_escapes_text():
    root = drawio(DomainModel(classes=[DomainClass(name="<b>&")]))
    box = next(cell for cell in root.iter("mxCell") if cell.get("id") == "class-0")
    assert box.get("value") == "&lt;b&gt;&amp;"


def test_drawio_puts_the_composition_diamond_on_the_whole():
    root = drawio(shop())
    edge = next(cell for cell in root.iter("mxCell") if cell.get("edge"))
    assert "startArrow=diamondThin;startFill=1" in edge.get("style")


def test_plantuml():
    assert to_plantuml(shop()).splitlines() == [
        "@startuml",
        "class Encomenda {",
        "  data: Date",
        "}",
        "class Produto {",
        "",
        "}",
        'Encomenda "1" *-- "*" Produto',
        "@enduml",
    ]

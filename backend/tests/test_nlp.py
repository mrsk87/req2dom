from fakes import SHOP_DOCUMENT, FakeParser, sentence

from req2dom.domain.model import Attribute, RelationshipType
from req2dom.extraction.nlp.attributes import find_attributes
from req2dom.extraction.nlp.classes import find_class_names
from req2dom.extraction.nlp.document import normalize
from req2dom.extraction.nlp.extractor import NlpExtractor
from req2dom.extraction.nlp.relationships import find_relationships
from req2dom.extraction.text import remove_requirement_codes


def test_normalize_removes_accents():
    assert normalize("Preço") == "preco"


def test_requirement_codes_are_removed():
    assert remove_requirement_codes("RF1. O cliente compra. RNF 2 - É rápido.") == "O cliente compra.\nÉ rápido."


def test_extracts_classes_attributes_and_relationships():
    model = NlpExtractor(FakeParser(SHOP_DOCUMENT)).extract("ignored by the fake parser")

    product, customer = model.classes
    assert (product.name, customer.name) == ("Produto", "Cliente")
    assert product.attributes == [Attribute(name="preco", type="Double")]
    assert [item.target for item in customer.relationships] == ["Produto"]


def test_generic_nouns_and_attributes_are_not_classes():
    document = [sentence(("Sistema", "NOUN", "nsubj", 1), ("guardar", "VERB", "ROOT", 1), ("Nome", "NOUN", "obj", 1))]
    assert find_class_names(document) == {}


def test_attribute_belongs_to_the_subject_of_the_ownership_verb():
    # "Encomenda conter produto e ter data"
    document = [
        sentence(
            ("Encomenda", "NOUN", "nsubj", 1),
            ("conter", "VERB", "ROOT", 1),
            ("Produto", "NOUN", "obj", 1),
            ("ter", "VERB", "conj", 1),
            ("Data", "NOUN", "obj", 3),
        )
    ]
    assert list(find_attributes(document, {"encomenda", "produto"})) == ["encomenda"]
    relationships = find_relationships(document, {"encomenda": "Encomenda", "produto": "Produto"})
    assert relationships["encomenda"][0].type is RelationshipType.COMPOSITION


def test_a_broken_dependency_tree_does_not_loop_forever():
    document = [sentence(("criar", "VERB", "conj", 1), ("apagar", "VERB", "conj", 0), ("Nome", "NOUN", "obj", 1))]
    assert find_relationships(document, {"cliente": "Cliente"}) == {}
    assert find_attributes(document, {"cliente"}) == {}

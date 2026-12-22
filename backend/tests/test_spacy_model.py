"""Runs with a real language model. Skipped when the model is not installed."""

import pytest

from req2dom.extraction.nlp.extractor import NlpExtractor
from req2dom.extraction.nlp.spacy_parser import SpacyParser

spacy = pytest.importorskip("spacy")
MODEL = "pt_core_news_sm"

REQUIREMENTS = """RF1. O cliente pode adicionar produtos ao carrinho e fazer encomendas.
RF2. Cada produto tem um nome, uma descrição e um preço.
RF3. A encomenda contém vários produtos e tem uma data e um estado."""


@pytest.mark.skipif(not spacy.util.is_package(MODEL), reason=f"{MODEL} is not installed")
def test_real_requirements():
    model = NlpExtractor(SpacyParser(MODEL)).extract(REQUIREMENTS)
    classes = {item.name: item for item in model.classes}

    assert {"Cliente", "Produto", "Carrinho", "Encomenda"} <= classes.keys()
    assert [item.name for item in classes["Produto"].attributes] == ["nome", "descricao", "preco"]
    assert [item.name for item in classes["Encomenda"].attributes] == ["data", "estado"]
    assert "Produto" in [item.target for item in classes["Cliente"].relationships]

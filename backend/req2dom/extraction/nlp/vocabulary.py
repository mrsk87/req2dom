"""Portuguese words that guide the extraction, written in lowercase and without accents."""

from ...domain.model import RelationshipType

# Too generic to be a class.
IGNORED_NOUNS = {
    *("sistema", "aplicacao", "plataforma", "funcionalidade", "requisito", "utilizacao", "opcao", "gestao"),
    *("dado", "informacao", "processo", "resultado", "erro", "condicao", "objetivo", "caso", "exemplo", "lista"),
    *("forma", "modo", "vez", "tempo", "lugar", "coisa", "parte", "meio"),
}

ATTRIBUTE_TYPES = {
    "nome": "String",
    "titulo": "String",
    "descricao": "String",
    "email": "String",
    "e-mail": "String",
    "password": "String",
    "palavra-passe": "String",
    "telefone": "String",
    "telemovel": "String",
    "morada": "String",
    "endereco": "String",
    "codigo": "String",
    "referencia": "String",
    "nif": "String",
    "estado": "String",
    "tipo": "String",
    "cor": "String",
    "marca": "String",
    "comentario": "String",
    "numero": "Integer",
    "quantidade": "Integer",
    "stock": "Integer",
    "idade": "Integer",
    "duracao": "Integer",
    "preco": "Double",
    "valor": "Double",
    "custo": "Double",
    "total": "Double",
    "peso": "Double",
    "altura": "Double",
    "data": "Date",
    "prazo": "Date",
    "hora": "Time",
}

# "O produto tem um preço": the subject owns the attribute.
OWNERSHIP_VERBS = {"ter", "tem", "possuir", "possui"}

# Some verbs also appear as written in the text, because language models often miss their lemma.
VERB_RELATIONSHIPS = {
    "conter": RelationshipType.COMPOSITION,
    "contem": RelationshipType.COMPOSITION,
    "incluir": RelationshipType.COMPOSITION,
    "compor": RelationshipType.COMPOSITION,
    "gerir": RelationshipType.AGGREGATION,
    "gere": RelationshipType.AGGREGATION,
    "agrupar": RelationshipType.AGGREGATION,
    "usar": RelationshipType.DEPENDENCY,
    "utilizar": RelationshipType.DEPENDENCY,
    "consultar": RelationshipType.DEPENDENCY,
}

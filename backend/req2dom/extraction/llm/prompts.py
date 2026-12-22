from ...domain.model import DomainModel

_OUTPUT_FORMAT = """Responde apenas com JSON válido, sem texto adicional, neste formato:
{
  "classes": [
    {
      "name": "NomeDaClasse",
      "attributes": [{"name": "nomeDoAtributo", "type": "String|Integer|Double|Boolean|Date|DateTime"}],
      "relationships": [
        {
          "target": "OutraClasse",
          "type": "association|aggregation|composition|inheritance|dependency",
          "source_multiplicity": "1|0..1|1..*|*",
          "target_multiplicity": "1|0..1|1..*|*"
        }
      ]
    }
  ]
}"""

_RULES = """Regras:
1. Usa os substantivos principais como classes, no singular.
2. Inclui os atributos referidos nos requisitos e escolhe o tipo adequado.
3. Cria relações apenas entre classes da lista.
4. Não trates o próprio sistema como uma classe."""


def build_extraction_prompt(requirements: str) -> str:
    return f"""Extrai o modelo de domínio destes requisitos de software.

Requisitos:
{requirements}

{_RULES}

{_OUTPUT_FORMAT}"""


def build_refinement_prompt(requirements: str, draft: DomainModel) -> str:
    return f"""Revê e completa este modelo de domínio, obtido por análise automática dos requisitos.

Requisitos:
{requirements}

Modelo inicial:
{draft.model_dump_json(indent=2)}

{_RULES}

{_OUTPUT_FORMAT}"""

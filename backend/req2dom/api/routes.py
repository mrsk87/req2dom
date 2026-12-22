from typing import Annotated

from fastapi import APIRouter, Depends, Request

from ..domain.operations import clean
from ..errors import ExtractionError
from ..export.drawio import to_drawio
from ..export.layout import create_layout
from ..export.plantuml import to_plantuml
from ..extraction.registry import ExtractorRegistry
from .schemas import DiagramRequest, DiagramResponse, StatusResponse

router = APIRouter(prefix="/api")


def get_registry(request: Request) -> ExtractorRegistry:
    return request.app.state.registry


@router.get("/status")
def get_status(request: Request) -> StatusResponse:
    return StatusResponse(openrouter_key_configured=bool(request.app.state.settings.openrouter_api_key))


# A plain "def" makes FastAPI run it in a thread, so a slow model does not block other requests.
@router.post("/diagrams")
def create_diagram(
    body: DiagramRequest, registry: Annotated[ExtractorRegistry, Depends(get_registry)]
) -> DiagramResponse:
    api_key = body.api_key.get_secret_value() if body.api_key else None
    model = clean(registry.get(body.method, api_key=api_key, model=body.model).extract(body.text))
    if not model.classes:
        raise ExtractionError("Não encontrei classes neste texto. Descreve quem usa o sistema e o que pode fazer.")
    layout = create_layout(model)
    return DiagramResponse(
        classes=model.classes, layout=layout, drawio=to_drawio(model, layout), plantuml=to_plantuml(model)
    )

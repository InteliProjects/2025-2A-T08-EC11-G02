"""Health check endpoint."""
from sanic import Blueprint, response
from sanic.request import Request
from sanic.response import JSONResponse

from app.schemas.prediction import HealthResponse

health_bp = Blueprint("health", url_prefix="/v1/health")


@health_bp.get("")
async def health_check(request: Request) -> JSONResponse:
    """
    Health check endpoint.

    Returns:
        JSON response with service health status (200 if healthy, 503 if unhealthy)
    """
    model = request.app.ctx.model

    status_code = 200
    status_text = "healthy"

    if not model.is_loaded:
        status_text = "unhealthy"
        status_code = 503

    health_data = HealthResponse(
        status=status_text,
        predictor_loaded=model.is_loaded,
        predictor_type="mock" if model.use_mock else "real"
    )

    return response.json(health_data.model_dump(), status=status_code)

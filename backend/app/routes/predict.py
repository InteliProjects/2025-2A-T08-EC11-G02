"""Prediction endpoint."""
import logging
from sanic import Blueprint, response
from sanic.request import Request
from sanic.response import JSONResponse
from pydantic import ValidationError

from app.schemas.prediction import PredictionRequest, PredictionResponse
from app.config import config

logger = logging.getLogger(__name__)

predict_bp = Blueprint("predict", url_prefix="/v1/predict")


@predict_bp.post("")
async def predict(request: Request) -> JSONResponse:
    """
    Prediction endpoint.

    Expects JSON body:
    {
        "features": {
            "feature_name1": float,
            "feature_name2": float,
            ...
        }
    }

    Returns:
    {
        "prediction": float
    }
    """
    try:
        if not request.json:
            return response.json(
                {"error": "Request body is required"},
                status=400
            )

        req_data = PredictionRequest(**request.json)

        missing_features = set(config.FEATURE_NAMES) - set(req_data.features.keys())
        if missing_features:
            return response.json(
                {
                    "error": "Missing required features",
                    "missing": list(missing_features),
                    "required": config.FEATURE_NAMES
                },
                status=400
            )

        model = request.app.ctx.model
        prediction_value = model.predict(req_data.features)

        resp = PredictionResponse(prediction=prediction_value)

        logger.info(
            "Prediction made: %s -> %s",
            req_data.features,
            prediction_value
        )

        return response.json(resp.model_dump())

    except (ValidationError, ValueError) as e:
        logger.error("Validation/Value error: %s", str(e))

        error_details = {"error": "Invalid request", "message": str(e)}
        if isinstance(e, ValidationError):
            error_details["details"] = e.errors()

        return response.json(error_details, status=400)
    except Exception as e:
        logger.error("Prediction error: %s", str(e), exc_info=True)

        error_response = {"error": "Internal server error"}
        if config.DEBUG:
            error_response["message"] = str(e)

        return response.json(error_response, status=500)

"""Request/Response schemas."""
import math
from pydantic import BaseModel, Field, field_validator, ConfigDict


class PredictionRequest(BaseModel):
    """Prediction request schema."""

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "features": {
                    "feature1": 1.5,
                    "feature2": 2.3
                }
            }
        }
    )

    features: dict[str, float] = Field(..., description="Input features as key-value pairs")

    @field_validator("features")
    @classmethod
    def validate_features(cls, v):
        """Validate that features dict is not empty and values are valid numeric."""
        if not v:
            raise ValueError("features dict cannot be empty")

        for key, value in v.items():
            if not isinstance(value, (int, float)):
                raise ValueError(f"Feature '{key}' must be numeric, got {type(value).__name__}")
            if isinstance(value, float) and (math.isnan(value) or math.isinf(value)):
                raise ValueError(f"Feature '{key}' contains invalid value: {value}")

        return v


class PredictionResponse(BaseModel):
    """Prediction response schema."""

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "prediction": 1.82
            }
        }
    )

    prediction: float = Field(..., description="Model prediction output")


class HealthResponse(BaseModel):
    """Health check response schema."""

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "status": "healthy",
                "predictor_loaded": True,
                "predictor_type": "mock"
            }
        }
    )

    status: str = Field(..., description="Service status")
    predictor_loaded: bool = Field(..., description="Whether predictor is loaded")
    predictor_type: str = Field(..., description="Predictor type (mock or real)")

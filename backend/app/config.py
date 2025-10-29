"""Application configuration."""
import os
import logging
from dataclasses import dataclass, field
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)


@dataclass
class Config:
    """Application configuration."""

    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"

    MODEL_PATH: str = os.getenv("MODEL_PATH", "models/model.h5")
    USE_MOCK: bool = os.getenv("USE_MOCK", "True").lower() == "true"

    FEATURE_NAMES: list[str] = field(default_factory=list)

    def __post_init__(self):
        """Validate and parse configuration."""
        if not (1 <= self.PORT <= 65535):
            raise ValueError(f"Invalid PORT: {self.PORT}. Must be between 1-65535")

        if not self.HOST:
            raise ValueError("HOST cannot be empty")

        feature_names_str = os.getenv("FEATURE_NAMES", "feature1,feature2")
        self.FEATURE_NAMES = [name.strip() for name in feature_names_str.split(",") if name.strip()]

        if not self.FEATURE_NAMES:
            raise ValueError("FEATURE_NAMES cannot be empty")

        if len(self.FEATURE_NAMES) != len(set(self.FEATURE_NAMES)):
            raise ValueError("FEATURE_NAMES contains duplicates")

        if not self.USE_MOCK:
            if not self.MODEL_PATH:
                raise ValueError("MODEL_PATH is required when USE_MOCK=False")

            model_file = Path(self.MODEL_PATH)
            if not model_file.suffix in ['.h5', '.keras']:
                logger.warning(
                    f"MODEL_PATH '{self.MODEL_PATH}' has unexpected extension. "
                    f"Expected .h5 or .keras"
                )


config = Config()

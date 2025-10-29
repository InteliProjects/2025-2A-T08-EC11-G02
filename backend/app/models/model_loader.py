"""Model loader and predictor."""
import logging
import numpy as np
from typing import Optional
from pathlib import Path

logger = logging.getLogger(__name__)


class MockModel:
    """Mock model for testing."""

    def predict(self, features: np.ndarray) -> np.ndarray:
        """
        Mock prediction: simple weighted average.

        Args:
            features: Array of shape (batch_size, n_features)

        Returns:
            Predictions of shape (batch_size, 1)
        """
        n_features = features.shape[1]
        weights = np.array([1.0 / n_features] * n_features)
        result = np.dot(features, weights)
        return result.reshape(-1, 1)


class ModelLoader:
    """Manages model loading and predictions."""

    def __init__(
        self,
        model_path: Optional[str] = None,
        use_mock: bool = True,
        feature_names: Optional[list[str]] = None
    ):
        """
        Initialize model loader.

        Args:
            model_path: Path to .h5 model file
            use_mock: If True, use mock model instead of loading from file
            feature_names: List of expected feature names in order
        """
        self.model_path = model_path
        self.use_mock = use_mock
        self.feature_names = feature_names or []
        self.model = None
        self._load_model()

    def _load_model(self):
        """Load the model (mock or real)."""
        if self.use_mock:
            logger.info("Loading mock model")
            self.model = MockModel()
            return

        if not self.model_path:
            raise ValueError("MODEL_PATH is required when USE_MOCK=False")

        model_file = Path(self.model_path)

        if not model_file.exists():
            raise FileNotFoundError(f"Model file not found: {self.model_path}")

        if not model_file.is_file():
            raise ValueError(f"MODEL_PATH is not a file: {self.model_path}")

        if model_file.suffix not in ['.h5', '.keras']:
            raise ValueError(f"Invalid model file extension: {model_file.suffix}. Expected .h5 or .keras")

        logger.info("Loading model from %s", self.model_path)
        try:
            import tensorflow as tf
            self.model = tf.keras.models.load_model(str(model_file))
            logger.info("Model loaded successfully")
        except Exception as e:
            logger.error("Failed to load model: %s", str(e), exc_info=True)
            raise

    def predict(self, features_dict: dict[str, float]) -> float:
        """
        Make a prediction.

        Args:
            features_dict: Dictionary mapping feature names to values

        Returns:
            Prediction value

        Raises:
            ValueError: If required features are missing
        """
        try:
            feature_values = [features_dict[name] for name in self.feature_names]
        except KeyError as e:
            raise ValueError(f"Missing required feature: {e}") from e

        features = np.array([feature_values], dtype=np.float32)
        prediction = self.model.predict(features)
        prediction_value = float(np.ravel(prediction)[0])

        return prediction_value

    @property
    def is_loaded(self) -> bool:
        """Check if model is loaded."""
        return self.model is not None

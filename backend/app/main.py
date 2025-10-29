"""Main application entry point."""
import logging
from sanic import Sanic
from sanic.request import Request
from sanic.response import JSONResponse, json
from asyncio import AbstractEventLoop

from app.config import config
from app.routes.health import health_bp
from app.routes.predict import predict_bp
from app.models.model_loader import ModelLoader

logging.basicConfig(
    level=logging.INFO if not config.DEBUG else logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def create_app() -> Sanic:
    """Create and configure Sanic application."""
    app = Sanic("prediction-api")

    app.blueprint(health_bp)
    app.blueprint(predict_bp)

    @app.get("/")
    async def root(request: Request) -> JSONResponse:
        return json({
            "message": "Prediction API",
            "version": "1.0.0",
            "endpoints": {
                "health": "/v1/health",
                "predict": "/v1/predict"
            }
        })

    @app.before_server_start
    async def setup(app: Sanic, loop: AbstractEventLoop) -> None:
        logger.info("Starting Prediction API...")
        logger.info("Config: HOST=%s, PORT=%s", config.HOST, config.PORT)
        logger.info("Model: USE_MOCK=%s", config.USE_MOCK)

        try:
            app.ctx.model = ModelLoader(
                model_path=config.MODEL_PATH,
                use_mock=config.USE_MOCK,
                feature_names=config.FEATURE_NAMES
            )
            logger.info("Model loaded successfully")
        except Exception as e:
            logger.error("Failed to load model: %s", str(e), exc_info=True)
            raise

    @app.before_server_stop
    async def cleanup(app: Sanic, loop: AbstractEventLoop) -> None:
        logger.info("Shutting down gracefully...")
        logger.info("Shutdown complete")

    return app


app = create_app()


if __name__ == "__main__":
    app.run(
        host=config.HOST,
        port=config.PORT,
        debug=config.DEBUG,
        auto_reload=config.DEBUG
    )

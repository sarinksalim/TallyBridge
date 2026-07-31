import logging

from flask import Flask
from waitress import serve

from config import Config
from routes import register_routes


def create_app():
    app = Flask(__name__)

    logging.basicConfig(
        level=getattr(logging, Config.LOG_LEVEL.upper()),
        format="%(asctime)s | %(levelname)s | %(message)s",
    )

    logger = logging.getLogger(__name__)
    logger.info("Starting TallyBridge...")

    register_routes(app)

    return app


app = create_app()


if __name__ == "__main__":
    serve(
        app,
        host=Config.HOST,
        port=Config.PORT,
    )
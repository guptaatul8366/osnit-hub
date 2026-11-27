
from flask import Flask, jsonify
from sqlalchemy import text

from .config import Config
from .extensions import db, jwt


def create_app():
    app = Flask(__name__)

    # Load application configuration
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    jwt.init_app(app)

    # Basic API health check
    @app.get("/api/health")
    def health_check():
        return jsonify({
            "status": "success",
            "message": "OSINT Hub API is running"
        }), 200

    # Database connection health check
    @app.get("/api/health/db")
    def database_health_check():
        try:
            db.session.execute(text("SELECT 1"))

            return jsonify({
                "status": "success",
                "database": "connected"
            }), 200

        except Exception:
            app.logger.exception("Database connection failed")

            return jsonify({
                "status": "error",
                "database": "unavailable"
            }), 503

    return app


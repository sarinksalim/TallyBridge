from flask import Blueprint, jsonify

health_bp = Blueprint("health", __name__)


@health_bp.get("/")
def home():
    return jsonify(
        {
            "application": "TallyBridge",
            "message": "TallyBridge API is running.",
        }
    )


@health_bp.get("/health")
def health():
    return jsonify(
        {
            "status": "healthy",
            "application": "TallyBridge",
            "version": "2.0.0",
        }
    )
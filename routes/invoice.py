from flask import Blueprint, jsonify

invoice_bp = Blueprint("invoice", __name__, url_prefix="/api")


@invoice_bp.post("/invoice")
def create_invoice():
    return jsonify(
        {
            "success": True,
            "message": "Invoice endpoint is ready."
        }
    )
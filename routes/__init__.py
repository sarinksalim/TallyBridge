from .health import health_bp
from .invoice import invoice_bp


def register_routes(app):
    """
    Register all application routes.
    """

    app.register_blueprint(health_bp)
    app.register_blueprint(invoice_bp)
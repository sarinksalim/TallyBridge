import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()


class Config:
    """Application configuration."""

    # ---------------------------------
    # Flask
    # ---------------------------------

    HOST = os.getenv("HOST", "0.0.0.0")
    PORT = int(os.getenv("PORT", 5001))
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"

    # ---------------------------------
    # Tally
    # ---------------------------------

    TALLY_URL = os.getenv("TALLY_URL", "http://localhost:9000")
    TALLY_COMPANY = os.getenv("TALLY_COMPANY", "")
    AUTO_DETECT_COMPANY = (
        os.getenv("AUTO_DETECT_COMPANY", "False").lower() == "true"
    )

    # ---------------------------------
    # Zoho Creator
    # ---------------------------------

    ZOHO_OWNER = os.getenv("ZOHO_OWNER", "")
    ZOHO_APP = os.getenv("ZOHO_APP", "")

    CLIENT_ID = os.getenv("CLIENT_ID", "")
    CLIENT_SECRET = os.getenv("CLIENT_SECRET", "")
    REFRESH_TOKEN = os.getenv("REFRESH_TOKEN", "")

    CUSTOMER_REPORT = os.getenv("CUSTOMER_REPORT", "")
    COMPANY_REPORT = os.getenv("COMPANY_REPORT", "")

    CUSTOMER_NAME_FIELD = os.getenv("CUSTOMER_NAME_FIELD", "")
    COMPANY_NAME_FIELD = os.getenv("COMPANY_NAME_FIELD", "")

    # ---------------------------------
    # Voucher
    # ---------------------------------

    VOUCHER_TYPE = os.getenv("VOUCHER_TYPE", "Sales")
    DATE_FORMAT = os.getenv("DATE_FORMAT", "%Y%m%d")

    # ---------------------------------
    # Logging
    # ---------------------------------

    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FOLDER = os.getenv("LOG_FOLDER", "logs")
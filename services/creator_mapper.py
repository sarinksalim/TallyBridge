from datetime import datetime
from decimal import Decimal

from models import (
    Invoice,
    InvoiceHeader,
    InvoiceLine,
    TransportationLine,
)


class CreatorMapper:
    """
    Maps a Zoho Creator Invoice JSON
    into the internal Invoice model.
    """

    @staticmethod
    def to_decimal(value) -> Decimal:
        if value in (None, ""):
            return Decimal("0.00")

        try:
            return Decimal(str(value))
        except Exception:
            return Decimal("0.00")

    @staticmethod
    def to_date(value):
        if not value:
            return None

        # Expected format: 31-Jul-2026
        try:
            return datetime.strptime(value, "%d-%b-%Y").date()
        except Exception:
            pass

        # Expected format: 2026-07-31
        try:
            return datetime.strptime(value, "%Y-%m-%d").date()
        except Exception:
            return None

    @staticmethod
    def text(value):
        if value is None:
            return ""
        return str(value).strip()

    def map(self, data: dict) -> Invoice:

        header = InvoiceHeader(
            invoice_number=self.text(data.get("Invoice_Number")),
            invoice_date=self.to_date(data.get("invoice_date")),
            job_number=self.text(data.get("Job_Number")),
            job_under=self.text(data.get("Job_Under")),
            customer=self.text(data.get("Customer_Name")),
            assignor=self.text(data.get("Assignor")),
            remarks=self.text(data.get("Remarks")),
        )

        invoice = Invoice(header=header)

        # -----------------------------
        # Invoice Lines
        # -----------------------------

        for row in data.get("Invoice_Lines", []):

            invoice.invoice_lines.append(
                InvoiceLine(
                    charge_type=self.text(row.get("Charge_Type")),
                    description=self.text(row.get("Description")),
                    qty=self.to_decimal(row.get("Qty")),
                    rate=self.to_decimal(row.get("Rate")),
                    taxable_value=self.to_decimal(
                        row.get("Taxable_Value")
                    ),
                    vat=self.to_decimal(row.get("VAT")),
                    gross_amount=self.to_decimal(
                        row.get("Gross_Amount")
                    ),
                )
            )

        # -----------------------------
        # Transportation Charges
        # -----------------------------

        for row in data.get(
            "Transportation_Charges", []
        ):

            invoice.transportation_lines.append(
                TransportationLine(
                    container_number=self.text(
                        row.get("Container_Number")
                    ),
                    trip_date=self.to_date(
                        row.get("Trip_Date")
                    ),
                    description=self.text(
                        row.get("Transportation_Description")
                    ),
                    charge_type=self.text(
                        row.get("Type_field")
                    ),
                    qty=self.to_decimal(row.get("Qty")),
                    rate=self.to_decimal(row.get("Rate")),
                    taxable_value=self.to_decimal(
                        row.get("Taxable_Value")
                    ),
                    vat=self.to_decimal(row.get("VAT")),
                    gross_amount=self.to_decimal(
                        row.get("Gross_Amount")
                    ),
                )
            )

        return invoice
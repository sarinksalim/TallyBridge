from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from typing import List


@dataclass
class InvoiceLine:
    charge_type: str
    description: str
    qty: Decimal
    rate: Decimal
    taxable_value: Decimal
    vat: Decimal
    gross_amount: Decimal


@dataclass
class TransportationLine:
    container_number: str
    trip_date: date | None
    description: str
    charge_type: str
    qty: Decimal
    rate: Decimal
    taxable_value: Decimal
    vat: Decimal
    gross_amount: Decimal


@dataclass
class InvoiceHeader:
    invoice_number: str
    invoice_date: date

    job_number: str
    job_under: str

    customer: str
    assignor: str

    remarks: str = ""


@dataclass
class Invoice:
    header: InvoiceHeader

    invoice_lines: List[InvoiceLine] = field(default_factory=list)
    transportation_lines: List[TransportationLine] = field(default_factory=list)

    @property
    def taxable_total(self) -> Decimal:
        total = Decimal("0.00")

        for line in self.invoice_lines:
            total += line.taxable_value

        for line in self.transportation_lines:
            total += line.taxable_value

        return total

    @property
    def vat_total(self) -> Decimal:
        total = Decimal("0.00")

        for line in self.invoice_lines:
            total += line.vat

        for line in self.transportation_lines:
            total += line.vat

        return total

    @property
    def grand_total(self) -> Decimal:
        return self.taxable_total + self.vat_total
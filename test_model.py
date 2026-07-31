from datetime import date
from decimal import Decimal

from models import Invoice, InvoiceHeader

header = InvoiceHeader(
    invoice_number="INV-001",
    invoice_date=date.today(),
    job_number="JOB001",
    job_under="Export",
    customer="ABC Trading",
    assignor="XYZ Logistics",
)

invoice = Invoice(header=header)

print(invoice.header.customer)
print(invoice.taxable_total)
print(invoice.vat_total)
print(invoice.grand_total)
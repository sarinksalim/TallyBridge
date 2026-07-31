from services import CreatorMapper

sample = {
    "Invoice_Number": "INV-1001",
    "invoice_date": "2026-07-31",
    "Job_Number": "JOB001",
    "Job_Under": "Export",
    "Customer_Name": "ABC Trading",
    "Assignor": "XYZ Logistics",
    "Remarks": "Test Invoice",

    "Invoice_Lines": [
        {
            "Charge_Type": "Transportation",
            "Description": "Dubai Delivery",
            "Qty": 2,
            "Rate": 500,
            "Taxable_Value": 1000,
            "VAT": 50,
            "Gross_Amount": 1050,
        }
    ],

    "Transportation_Charges": [
        {
            "Transportation_Description": "Container Movement",
            "Trip_Date": "2026-07-31",
            "Container_Number": "MSCU1234567",
            "Type_field": "Transportation",
            "Qty": 1,
            "Rate": 750,
            "Taxable_Value": 750,
            "VAT": 37.5,
            "Gross_Amount": 787.5,
        }
    ],
}

mapper = CreatorMapper()

invoice = mapper.map(sample)

print(invoice.header.customer)
print(invoice.header.invoice_number)
print(invoice.taxable_total)
print(invoice.vat_total)
print(invoice.grand_total)
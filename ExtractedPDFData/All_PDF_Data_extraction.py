import pdfplumber
import json
import os

# Ask user for PDF file at runtime
pdf_path = input("Enter the path to the PDF file: ").strip()

if not os.path.isfile(pdf_path):
    raise FileNotFoundError(f"File not found: {pdf_path}")

tables_data = {}

with pdfplumber.open(pdf_path) as pdf:
    for page_num, page in enumerate(pdf.pages, start=1):
        tables = page.extract_tables()
        page_tables = []

        for t_index, table in enumerate(tables, start=1):
            cleaned_rows = []
            for row in table:
                filtered_row = [cell.strip() for cell in row if cell and cell.strip()]
                if filtered_row:
                    cleaned_rows.append(filtered_row)

            if cleaned_rows:
                page_tables.append({
                    "table_number": t_index,
                    "rows": cleaned_rows
                })

        if page_tables:
            tables_data[f"page_{page_num}"] = page_tables

# Save JSON next to the PDF, using same base name
out_name = os.path.splitext(os.path.basename(pdf_path))[0] + "_tables.json"
with open(out_name, "w", encoding="utf-8") as f:
    json.dump(tables_data, f, ensure_ascii=False, indent=4)

print(f"✅ Cleaned table data saved to {out_name}")




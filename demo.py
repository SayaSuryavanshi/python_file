import pdfplumber
import json
import os

pdf_path=input("Enter pdf file name: ").strip()

if not os.path.isfile(pdf_path):
    raise FileNotFoundError(f"File not found : {pdf_path}")

tables_data=[]

with pdfplumber.open(pdf_path) as pdf:
    for page_num, page in enumerate(pdf.pages, start=1):
        tables=page.extract_table()
        page_tables=[]

        for t_index, table in enumerate(tables, start=1):
            cleaned_rows=[]
            for row in table:
                filtered_row=[cell.strip() for cell in row if cell and cell.strip()]

                if filtered_row:
                    cleaned_rows.append(filtered_row)

            if cleaned_rows:
                page_tables.append({
                    "table number":t_index,
                    "rows":cleaned_rows
                })

        if page_tables:
            tables_data[f"page_{page_num}"]= page_tables
            
            
out_name=os.path.splitext(os.path.basename(pdf_path))[0] + "_tables.json"
with open(out_name, "w", encoding="utf-8") as f:
    json.dumb(tables_data,f, ensur_ascii=False, indent=4)

print(f"cleaned table data saved to {out_name}")





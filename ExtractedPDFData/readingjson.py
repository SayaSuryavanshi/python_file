import json

# 1️⃣ Load JSON
with open("ExtractedPDFData\iFFCO_EBK_tables.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# 2️⃣ Loop through pages
# for page, tables in data.items():
#     print(f"--- {page} ---")
#     for table in tables:
#         tbl_no = table["table_number"]
#         rows = table["rows"]
#         print(f"Table {tbl_no}")
#         for row in rows:
#             print(row)


for page, tables in data.items():
    print(f"\n=== {page} ===")
    for t_idx, table in enumerate(tables, start=1):
        print(f"\n  Table {table['table_number']} (index {t_idx})")
        rows = table["rows"]
        for r_idx, row in enumerate(rows, start=1):
            print(f"    Row {r_idx}:")
            for c_idx, cell in enumerate(row, start=1):
                print(f"        Cell {c_idx}: {cell}")






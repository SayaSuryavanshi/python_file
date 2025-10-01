import pdfplumber

def search_pdf(pdf_path, query):
    results = []
    
    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages, start=1):
            text = page.extract_text()
            if text:
                for line in text.split("\n"):
                    if query.lower() in line.lower():
                        results.append((page_num, line.strip()))
    
    return results


# Example usage
pdf_file = "iFFCO_EBK.pdf"   # <-- replace with your PDF path
user_query = input("Enter text to search: ")
matches = search_pdf(pdf_file, user_query)

if matches:
    print(f"Found {len(matches)} matches:")
    for page, line in matches:
        print(f"Page {page}: {line}")
else:
    print("No matches found.")

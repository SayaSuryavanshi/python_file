import fitz  # PyMuPDF
import textract

def is_text_based(pdf_path):
    """
    Check if the PDF has an extractable text layer.
    If no text is found on first few pages, assume it's scanned.
    """
    doc = fitz.open(pdf_path)
    for i in range(min(3, len(doc))):  # check first 3 pages
        text = doc[i].get_text("text").strip()
        if text:  # Found real text
            return True
    return False


def search_pdf(pdf_path, query):
    results = []

    if is_text_based(pdf_path):
        print("✅ Detected: Text-based PDF. Using PyMuPDF search...")
        doc = fitz.open(pdf_path)
        for page_num, page in enumerate(doc, start=1):
            text_instances = page.search_for(query)
            for inst in text_instances:
                context = page.get_text("text")
                # Extract surrounding context (paragraphs)
                for para in context.split("\n\n"):
                    if query.lower() in para.lower():
                        results.append((page_num, para.strip()))
    else:
        print("🔍 Detected: Scanned PDF. Using OCR (textract)...")
        text = textract.process(pdf_path).decode("utf-8")
        for line in text.split("\n"):
            if query.lower() in line.lower():
                results.append(("OCR", line.strip()))

    return results


# ---------------- Example Usage ----------------
if __name__ == "__main__":
    pdf_file = "iFFCO_EBK.pdf"  # Replace with your file
    query = input("Enter text to search: ")

    matches = search_pdf(pdf_file, query)

    if matches:
        print(f"\nFound {len(matches)} matches:\n")
        for page, text in matches:
            print(f"Page {page}: {text}\n")
    else:
        print("No matches found.")



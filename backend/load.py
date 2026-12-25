from pathlib import Path
import pymupdf

pages = []

for pdf in sorted(Path("data").glob("*.pdf")):
    doc = pymupdf.open(pdf)
    for number, page in enumerate(doc, start=1):
        pages.append({
            "text": page.get_text(),
            "source": pdf.name,
            "page": number
        })
    print(pdf.name, "->", len(doc), "pages")

print("Total pages:", len(pages))

if pages:
    print(pages[0]["text"][:500])
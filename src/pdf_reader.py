

import pymupdf
pdf_path = "documents/employee_handbook.pdf" #"documents/dotcom_secrets.pdf"
document = pymupdf.open(pdf_path)
for page_number, page in enumerate(document, start=1):
    print("Page Number:", page_number)

    text = page.get_text()

    print(text)
document.close()

#----------------------------------#
#reusable code to read pdfs

import pymupdf

def read_pdf(pdf_path):
    document = pymupdf.open(pdf_path)
    pages = []

    for page_number, page in enumerate(document, start=1):
        text = page.get_text()
        pages.append({
            "page": page_number,
            "text": text
        })

    document.close()
    return pages

# Note: Update "doc/" if your folder is named "documents/"
pdf_path = "documents/dotcom_secrets.pdf"
result = read_pdf(pdf_path)

for page in result:
    print("Page:", page["page"])
    print("Text:", page["text"])



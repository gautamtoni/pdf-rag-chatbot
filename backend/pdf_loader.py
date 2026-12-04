
from pypdf import PdfReader


def load_pdf(uploaded_file):

    reader = PdfReader(uploaded_file)

    pages = []

    for page_number, page in enumerate(reader.pages):

        text = page.extract_text()

        if text and text.strip():

            pages.append({
                "text": text,
                "page": page_number + 1
            })

    return pages

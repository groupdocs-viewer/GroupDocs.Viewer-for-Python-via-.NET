import io

from groupdocs.viewer import Viewer
from groupdocs.viewer.options import PdfViewOptions

def render_pdf_to_memory():
    pdf = io.BytesIO()

    with Viewer("sample.docx") as viewer:
        viewer.view(PdfViewOptions(lambda: pdf))

    data = pdf.getvalue()
    print("PDF: %d bytes, starts with %r" % (len(data), data[:5]))

if __name__ == "__main__":
    render_pdf_to_memory()
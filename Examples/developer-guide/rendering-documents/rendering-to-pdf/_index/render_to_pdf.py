from groupdocs.viewer import Viewer
from groupdocs.viewer.options import PdfViewOptions

def render_to_pdf():
    # Load document
    with Viewer("sample.docx") as viewer:
        pdf_options = PdfViewOptions("output-to-pdf.pdf")
        viewer.view(pdf_options)

    print(f"\nSource document rendered successfully.")

if __name__ == "__main__":
    render_to_pdf()
from groupdocs.viewer import Viewer
from groupdocs.viewer.options import PdfViewOptions

def hello_world():
    # Load the document
    with Viewer("sample.docx") as viewer:
        # Render every page into one PDF file
        viewer.view(PdfViewOptions("output.pdf"))

    print("Document rendered successfully. Output saved to output.pdf.")

if __name__ == "__main__":
    hello_world()
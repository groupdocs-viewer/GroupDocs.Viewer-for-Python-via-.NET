from groupdocs.viewer import Viewer
from groupdocs.viewer.options import PngViewOptions

def render_document_to_png():
    # Load the document
    with Viewer("sample.docx") as viewer:
        # Create a PNG image for each page.
        # {0} is replaced with the current page number in the file name.
        viewOptions = PngViewOptions("render_document_to_png/page_{0}.png")
        viewer.view(viewOptions)

if __name__ == "__main__":
    render_document_to_png()
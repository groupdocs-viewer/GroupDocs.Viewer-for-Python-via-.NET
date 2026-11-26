from groupdocs.viewer import Viewer
from groupdocs.viewer.options import PngViewOptions

def render_specific_pages():
    # Load the document
    with Viewer("sample.docx") as viewer:
        # {0} is replaced with the current page number in the file name.
        viewOptions = PngViewOptions("render_specific_pages/page_{0}.png")
        # Render pages 1 and 3 only.
        viewer.view(viewOptions, [1, 3])

if __name__ == "__main__":
    render_specific_pages()
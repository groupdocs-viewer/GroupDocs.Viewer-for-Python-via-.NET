import io

from groupdocs.viewer import Viewer
from groupdocs.viewer.options import PngViewOptions

def render_png_pages_to_memory():
    pages = {}

    def create_page_stream(page_number):
        # Called once per page: return the stream the page is written to
        pages[page_number] = io.BytesIO()
        return pages[page_number]

    with Viewer("sample.docx") as viewer:
        viewer.view(PngViewOptions(create_page_stream))

    # Every buffer holds its page once view() returns
    for page_number in sorted(pages):
        print("page %d: %d bytes" % (page_number, len(pages[page_number].getvalue())))

if __name__ == "__main__":
    render_png_pages_to_memory()
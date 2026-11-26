import io

from groupdocs.viewer import CancellationTokenSource, OperationCanceledError, Viewer
from groupdocs.viewer.options import PngViewOptions

def cancel_after_two_pages():
    source = CancellationTokenSource()
    pages = {}

    def create_page_stream(page_number):
        pages[page_number] = io.BytesIO()
        if page_number == 2:
            # Any thread may cancel; here the render stops after page 2
            source.cancel()
        return pages[page_number]

    try:
        with Viewer("sample.docx") as viewer:
            viewer.view(PngViewOptions(create_page_stream), cancellation_token=source.token)
        print("rendered %d pages" % len(pages))
    except OperationCanceledError:
        print("cancelled after %d pages" % len(pages))

if __name__ == "__main__":
    cancel_after_two_pages()
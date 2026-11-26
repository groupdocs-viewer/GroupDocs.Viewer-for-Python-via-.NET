from groupdocs.viewer import Viewer
from groupdocs.viewer.options import HtmlViewOptions

def render_pdf_disable_char_grouping():
    # Load PDF document
    with Viewer("sample.pdf") as viewer:
        # Create an HTML file for each PDF page.
        # {0} is replaced with the current page number in the file name.
        viewOptions = HtmlViewOptions.for_embedded_resources("render_pdf_disable_char_grouping/pdf_disable_char_grouping_{0}.html")
        # Disable character grouping.
        viewOptions.pdf_options.disable_chars_grouping = True
        viewer.view(viewOptions)

if __name__ == "__main__":
    render_pdf_disable_char_grouping()
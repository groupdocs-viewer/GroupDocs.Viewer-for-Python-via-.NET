from groupdocs.viewer import Viewer
from groupdocs.viewer.options import HtmlViewOptions

def render_pdf_with_thai_marks_fixed():
    # Load PDF document
    with Viewer("sample.pdf") as viewer:
        viewOptions = HtmlViewOptions.for_embedded_resources("render_pdf_with_thai_marks_fixed/page_{0}.html")
        # Place Thai vowel and tone marks with their letters
        viewOptions.pdf_options.fix_thai_marks = True
        viewer.view(viewOptions)

if __name__ == "__main__":
    render_pdf_with_thai_marks_fixed()
from groupdocs.viewer import Viewer
from groupdocs.viewer.options import HtmlViewOptions

def render_to_html_embedded():
    # Create an HTML file for each page.
    # {0} is replaced with the current page number in the file name.
    with Viewer("sample.docx") as viewer:
        html_options = HtmlViewOptions.for_embedded_resources("page_{0}.html")
        viewer.view(html_options)

    print(f"\nSource document rendered successfully.")

if __name__ == "__main__":
    render_to_html_embedded()
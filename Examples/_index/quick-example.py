from groupdocs.viewer import Viewer
from groupdocs.viewer.options import HtmlViewOptions

# Render a DOCX file to HTML with embedded resources
with Viewer("sample.docx") as viewer:
    viewer.view(HtmlViewOptions.for_embedded_resources("page_{0}.html"))
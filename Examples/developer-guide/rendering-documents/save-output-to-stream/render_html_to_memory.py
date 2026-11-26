import io

from groupdocs.viewer import Viewer
from groupdocs.viewer.options import HtmlViewOptions

def render_html_to_memory():
    pages = {}
    resources = {}

    def create_page_stream(page_number):
        pages[page_number] = io.BytesIO()
        return pages[page_number]

    def create_resource_stream(page_number, resource_name):
        resources[(page_number, resource_name)] = io.BytesIO()
        return resources[(page_number, resource_name)]

    def create_resource_url(page_number, resource_name):
        # The address the HTML page uses for this resource
        return "/documents/sample/pages/%d/%s" % (page_number, resource_name)

    with Viewer("sample.docx") as viewer:
        viewer.view(HtmlViewOptions.for_external_resources(
            create_page_stream, create_resource_stream, create_resource_url))

    print("%d pages, %d resources" % (len(pages), len(resources)))
    html = pages[1].getvalue().decode("utf-8")
    print("page 1 links its resources:", "/documents/sample/pages/1/" in html)

if __name__ == "__main__":
    render_html_to_memory()
from groupdocs.viewer import Viewer
from groupdocs.viewer.options import HtmlViewOptions

def render_layers_to_html():
    # Load the CAD drawing
    with Viewer("sample.dwg") as viewer:
        options = HtmlViewOptions.for_embedded_resources("render_layers_to_html/page_{0}.html")
        # Put the objects of each layer under an element whose id is the layer name
        options.cad_options.enable_layered_rendering = True
        viewer.view(options)

if __name__ == "__main__":
    render_layers_to_html()
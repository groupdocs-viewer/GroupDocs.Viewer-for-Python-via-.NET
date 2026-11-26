import multiprocessing

from groupdocs.viewer import Viewer
from groupdocs.viewer.options import PdfViewOptions

def render_to_pdf(source_path, output_path):
    with Viewer(source_path) as viewer:
        viewer.view(PdfViewOptions(output_path))

def render_with_time_limit():
    # A new process, not a fork of this one
    context = multiprocessing.get_context("spawn")
    worker = context.Process(target=render_to_pdf, args=("sample.docx", "render_with_time_limit/output.pdf"))
    worker.start()
    worker.join(timeout=120)  # seconds
    if worker.is_alive():
        worker.terminate()
        worker.join()
        print("stopped: the render took longer than 120 seconds")
    else:
        print("rendered, exit code %d" % worker.exitcode)

if __name__ == "__main__":
    render_with_time_limit()
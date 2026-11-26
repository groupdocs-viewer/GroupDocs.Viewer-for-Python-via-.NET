from concurrent.futures import ThreadPoolExecutor

from groupdocs.viewer import Viewer
from groupdocs.viewer.options import PdfViewOptions

def render_to_pdf(job):
    source_path, output_path = job
    # A new Viewer for each render, created in the thread that uses it
    with Viewer(source_path) as viewer:
        viewer.view(PdfViewOptions(output_path))
    return output_path

def render_in_threads():
    jobs = [("sample.docx", "render_in_threads/output_%d.pdf" % number) for number in range(1, 4)]
    with ThreadPoolExecutor(max_workers=3) as pool:
        for output_path in pool.map(render_to_pdf, jobs):
            print("rendered", output_path)

if __name__ == "__main__":
    render_in_threads()
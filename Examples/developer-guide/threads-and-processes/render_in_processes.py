import multiprocessing

from groupdocs.viewer import Viewer
from groupdocs.viewer.options import PdfViewOptions

def render_to_pdf(job):
    source_path, output_path = job
    with Viewer(source_path) as viewer:
        viewer.view(PdfViewOptions(output_path))
    return output_path

def render_in_processes():
    jobs = [("sample.docx", "render_in_processes/output_%d.pdf" % number) for number in range(1, 4)]
    # "spawn" starts fresh processes; a fork of a process that has used GroupDocs cannot use it
    context = multiprocessing.get_context("spawn")
    with context.Pool(processes=2) as pool:
        for output_path in pool.map(render_to_pdf, jobs):
            print("rendered", output_path)

if __name__ == "__main__":
    render_in_processes()
from groupdocs.viewer import CancellationTokenSource, OperationCanceledError, Viewer
from groupdocs.viewer.options import HtmlViewOptions

def cancel_after_time_limit():
    source = CancellationTokenSource()
    # Cancel automatically after 60 seconds; source.cancel() stops it at once
    source.cancel_after(60)
    try:
        with Viewer("sample.docx") as viewer:
            options = HtmlViewOptions.for_embedded_resources("cancel_after_time_limit/page_{0}.html")
            viewer.view(options, cancellation_token=source.token)
        print("rendered before the time limit")
    except OperationCanceledError:
        print("cancelled: the render took longer than 60 seconds")

if __name__ == "__main__":
    cancel_after_time_limit()
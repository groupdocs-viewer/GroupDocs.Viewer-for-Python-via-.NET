# GroupDocs.Viewer for Python via .NET - Code Examples

[![banner](https://raw.githubusercontent.com/groupdocs/groupdocs.github.io/master/img/banners/groupdocs-viewer-python-net-banner.png)](https://releases.groupdocs.com/viewer/python-net/)

[Product Page](https://products.groupdocs.com/viewer/python-net/) | [Docs](https://docs.groupdocs.com/viewer/python-net/) | [Demos](https://products.groupdocs.app/viewer/family) | [API Reference](https://reference.groupdocs.com/viewer/python-net/) | [Blog](https://blog.groupdocs.com/category/viewer/) | [Search](https://search.groupdocs.com/) | [Free Support](https://forum.groupdocs.com/c/viewer/) | [Temporary License](https://purchase.groupdocs.com/temporary-license)

[GroupDocs.Viewer for Python via .NET](https://products.groupdocs.com/viewer/python-net/) is a document rendering API that renders 190+ file formats, including Word, Excel, PowerPoint, PDF, CAD drawings, email and archives, to HTML, PDF, PNG or JPEG, with no Microsoft Office or other external software required.

## Features

- **190+ Formats**: Render Microsoft Office, PDF, CAD, email, archives, images, and more.
- **Multiple Outputs**: Render to HTML with embedded or external resources, PDF, PNG, or JPEG.
- **Rendering to Memory**: Write pages and resources to `BytesIO` objects instead of files.
- **Page Control**: Render all pages, a selection, or a new order, and cancel a long render.
- **Document Inspection**: Read the format, pages, layers, and attachments without rendering.
- **Browser Viewer**: Open a document or a folder in the browser with the `groupdocs-viewer` command.
- **On-Premise**: No MS Office or internet connection required.

## Supported File Formats

GroupDocs.Viewer for Python via .NET supports a wide range of file formats, including Word, Excel, PowerPoint, PDF, Visio, Project, CAD, Email, Images, Archives, eBooks, Web, and many others. See the [full list of supported formats](https://docs.groupdocs.com/viewer/python-net/supported-document-formats/) for details.

## Get Started

1. **Set Up Environment**: Ensure that [Python 3.6+](https://www.python.org/downloads/) is installed on your system. The package itself supports Python 3.5-3.14; the examples use f-strings and need 3.6+.

2. **Get the Code**: Clone or download this repository.

   ```bash
   git clone git@github.com:groupdocs-viewer/GroupDocs.Viewer-for-Python-via-.NET.git
   ```

3. **Navigate to the `Examples` Folder**

   ```bash
   cd ./GroupDocs.Viewer-for-Python-via-.NET/Examples
   ```

4. **Install Package**: install dependencies with pip:

   ```bash
   pip install -r requirements.txt
   ```

   Alternatively, download the platform-specific `.whl` file from the [GroupDocs Releases](https://releases.groupdocs.com/viewer/python-net/) website (`win_amd64`, `manylinux*_x86_64`, `macosx_*_arm64`, `macosx_*_x86_64`) and `groupdocs_shared_net-26.11.0-py3-none-any.whl` from PyPI into one folder, for example `wheels`, and install both from there:

   ```bash
   pip install --no-index --find-links ./wheels groupdocs-viewer-net
   ```

5. **Configure License (Optional)**: `run_all_examples.py` applies a license automatically when the `GROUPDOCS_LIC_PATH` environment variable holds the absolute path of your `.lic` file.

   With a license applied, examples run with the full feature set; without one, only the first two pages of a document are rendered, and each rendered page carries an evaluation notice. Get a free 30-day [temporary license](https://purchase.groupdocs.com/temporary-license) for evaluation.

6. **Run the Examples**: To run all the examples, execute the following command:

   ```bash
   python ./run_all_examples.py
   ```

   You can also run individual examples by navigating to the folder containing the example script and running it. Output files are placed in the same folder as the script file.

## Run with Docker

The repository ships a `Dockerfile` that builds a Linux image with Python 3.13, the system packages the examples need (`libicu-dev`, `libfontconfig1`, `ttf-mscorefonts-installer`), and the `groupdocs-viewer-net` package preinstalled.

```bash
# Build the image
docker build -t viewer-examples .

# Run unlicensed (evaluation mode)
docker run --rm viewer-examples

# Run with a license mounted from the host
docker run --rm \
    -v /path/to/license:/lic:ro \
    -e GROUPDOCS_LIC_PATH=/lic/your-license.lic \
    viewer-examples
```

On Windows with Git Bash, set `export MSYS_NO_PATHCONV=1` before `docker run` to prevent MSYS from rewriting the mounted license path.

## AI agents and LLM integration

The `groupdocs-viewer-net` wheel ships a bundled `AGENTS.md` reference for AI coding assistants (Claude Code, Cursor, GitHub Copilot in agent mode, and similar). Once the package is installed, the reference is discovered automatically at `groupdocs/viewer/AGENTS.md` — it covers canonical imports, quick-start usage, licensing, the API surface table, and troubleshooting.

For on-demand documentation lookups, combine the bundled `AGENTS.md` with the GroupDocs MCP server at `https://docs.groupdocs.com/mcp`. See the [AI agents and LLM integration](https://docs.groupdocs.com/viewer/python-net/agents-and-llm-integration/) page for the per-tool setup snippets.

For an agent that works with documents itself, rather than writing code, the [GroupDocs.Viewer MCP server](https://docs.groupdocs.com/viewer/mcp/) runs locally, with nothing uploaded.

## Continuous integration

The `.github/workflows/` directory contains the CI matrix that runs the full example suite on every push. The matrix is reproducible locally via the `Dockerfile` above.

## More Resources

Find additional details and examples in the [GroupDocs.Viewer for Python via .NET documentation](https://docs.groupdocs.com/viewer/python-net/).

We also offer **GroupDocs.Viewer** packages for other platforms:
* [**GroupDocs.Viewer for .NET**](https://products.groupdocs.com/viewer/net/)
* [**GroupDocs.Viewer for Java**](https://products.groupdocs.com/viewer/java/)
* [**GroupDocs.Viewer for Node.js via Java**](https://products.groupdocs.com/viewer/nodejs-java/)

---

[Product Page](https://products.groupdocs.com/viewer/python-net/) | [Docs](https://docs.groupdocs.com/viewer/python-net/) | [Demos](https://products.groupdocs.app/viewer/family) | [API Reference](https://reference.groupdocs.com/viewer/python-net/) | [Blog](https://blog.groupdocs.com/category/viewer/) | [Search](https://search.groupdocs.com/) | [Free Support](https://forum.groupdocs.com/c/viewer/) | [Temporary License](https://purchase.groupdocs.com/temporary-license)

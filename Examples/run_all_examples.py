import os
import sys
import traceback
import subprocess

# Use UTF-8 for stdout on Windows to avoid encoding errors when printing
# output that contains special Unicode characters
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Console output colors
YELLOW = "\033[93m"
GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"

def print_intro():
    intro_text = """
=================================================================
Welcome to the GroupDocs.Viewer for Python via .NET Examples!
=================================================================

This script runs a series of examples showcasing how to render documents with GroupDocs.Viewer for Python via .NET.
Each example demonstrates different use cases and functionalities such as:

- Rendering documents to HTML (embedded or external resources), PDF, PNG, and JPEG.
- Rendering to memory, rendering specific pages, and cancelling a render.
- Format-specific options for spreadsheets, presentations, PDF, CAD, email, and archives.
- Retrieving file type, page count, and attachments.
- Loading documents from a path, a stream, or a URL, and password-protected files.
- Adding text watermarks, logging, and setting licenses.

Enjoy exploring the GroupDocs API!

=======================================================
"""
    print(intro_text)

def announce_license():
    """Report whether GROUPDOCS_LIC_PATH points at a usable license file."""
    license_path = os.environ.get("GROUPDOCS_LIC_PATH")
    if license_path and os.path.exists(license_path):
        print(GREEN + "License available at: " + license_path + RESET + "\n")
    else:
        print(YELLOW + "No license file found. Running in evaluation mode." + RESET + "\n")

def run_example(base_dir, example_path):
    """Run a single example as a subprocess via the _run_example.py wrapper.

    A fresh subprocess per example resets the evaluation build's documents-per-
    process budget; the wrapper applies the license and makes evaluation-mode and
    missing-font errors non-fatal so the suite stays green unlicensed."""
    full_path = os.path.join(base_dir, example_path)
    example_dir = os.path.dirname(full_path)
    wrapper = os.path.join(base_dir, "_run_example.py")
    result = subprocess.run(
        [sys.executable, wrapper, full_path], cwd=example_dir, env=os.environ.copy())
    if result.returncode != 0:
        raise RuntimeError("subprocess exited with code {}".format(result.returncode))

examples = [
    "getting-started/hello-world/hello_world.py",
    "getting-started/quick-start-guide/render_docx_to_html.py",
    "getting-started/quick-start-guide/render_docx_to_pdf.py",
    "getting-started/quick-start-guide/render_docx_to_png.py",
    "licensing/set_license_from_file.py",
    "licensing/set_license_from_stream.py",
    "licensing/set_metered_license.py",
    "rendering-basics/render-spreadsheets/render-excel-and-apple-numbers-spreadsheets/render_excel_to_html.py",
    "rendering-basics/render-spreadsheets/render-excel-and-apple-numbers-spreadsheets/render_numbers_to_html.py",
    "rendering-basics/render-spreadsheets/render-excel-and-apple-numbers-spreadsheets/render_excel_to_html_external.py",
    "rendering-basics/render-spreadsheets/render-excel-and-apple-numbers-spreadsheets/render_numbers_to_html_external.py",
    "rendering-basics/render-spreadsheets/render-excel-and-apple-numbers-spreadsheets/render_excel_to_single_html.py",
    "rendering-basics/render-spreadsheets/render-excel-and-apple-numbers-spreadsheets/render_excel_to_pdf.py",
    "rendering-basics/render-spreadsheets/render-excel-and-apple-numbers-spreadsheets/render_numbers_to_pdf.py",
    "rendering-basics/render-spreadsheets/render-excel-and-apple-numbers-spreadsheets/render_excel_to_png.py",
    "rendering-basics/render-spreadsheets/render-excel-and-apple-numbers-spreadsheets/render_numbers_to_png.py",
    "rendering-basics/render-spreadsheets/render-excel-and-apple-numbers-spreadsheets/render_excel_to_jpg.py",
    "rendering-basics/render-spreadsheets/render-excel-and-apple-numbers-spreadsheets/render_numbers_to_jpg.py",
    "rendering-basics/render-spreadsheets/render-excel-and-apple-numbers-spreadsheets/render_csv_with_separator_detection.py",
    "rendering-basics/render-spreadsheets/render-excel-and-apple-numbers-spreadsheets/get_worksheet_names.py",
    "rendering-basics/render-word-documents/render_word_to_html.py",
    "rendering-basics/render-word-documents/render_word_to_html_external.py",
    "rendering-basics/render-word-documents/render_word_to_pdf.py",
    "rendering-basics/render-word-documents/render_word_to_png.py",
    "rendering-basics/render-word-documents/render_word_to_jpg.py",
    "rendering-basics/render-word-documents/render_word_with_margins.py",
    "rendering-basics/render-word-documents/render_word_with_tracked_changes.py",
    "rendering-basics/render-word-documents/render_word_with_comments.py",
    "rendering-basics/render-pdf-documents/render_pdf_to_html.py",
    "rendering-basics/render-pdf-documents/render_pdf_to_html_external.py",
    "rendering-basics/render-pdf-documents/render_pdf_with_image_quality.py",
    "rendering-basics/render-pdf-documents/render_pdf_text_as_image.py",
    "rendering-basics/render-pdf-documents/render_pdf_with_layered_rendering.py",
    "rendering-basics/render-pdf-documents/render_pdf_with_thai_marks_fixed.py",
    "rendering-basics/render-pdf-documents/render_pdf_to_png.py",
    "rendering-basics/render-pdf-documents/render_pdf_to_jpg.py",
    "rendering-basics/render-pdf-documents/render_pdf_preserve_page_size.py",
    "rendering-basics/render-pdf-documents/render_pdf_with_font_hinting.py",
    "rendering-basics/render-pdf-documents/render_pdf_disable_char_grouping.py",
    "rendering-basics/render-pdf-documents/render_pdf_with_comments.py",
    "rendering-basics/render-pdf-documents/get_pdf_information.py",
    "rendering-basics/render-pdf-documents/extract_pdf_text.py",
    "rendering-basics/render-spreadsheets/split-worksheet-into-pages/split_by_page_breaks.py",
    "rendering-basics/render-spreadsheets/split-worksheet-into-pages/split_by_rows.py",
    "rendering-basics/render-spreadsheets/split-worksheet-into-pages/split_by_rows_and_columns.py",
    "rendering-basics/render-spreadsheets/split-worksheet-into-pages/render_print_area.py",
    "rendering-basics/render-spreadsheets/split-worksheet-into-pages/render_one_page_per_sheet.py",
    "rendering-basics/render-spreadsheets/split-worksheet-into-pages/render_print_area_and_page_breaks.py",
    "rendering-basics/render-spreadsheets/specify-rendering-options/render_headings.py",
    "rendering-basics/render-spreadsheets/specify-rendering-options/render_grid_lines.py",
    "rendering-basics/render-spreadsheets/specify-rendering-options/set_text_overflow_mode.py",
    "rendering-basics/render-spreadsheets/specify-rendering-options/render_hidden_rows_and_columns.py",
    "rendering-basics/render-spreadsheets/specify-rendering-options/render_hidden_pages.py",
    "rendering-basics/render-spreadsheets/specify-rendering-options/skip_empty_rows_and_columns.py",
    "rendering-basics/render-spreadsheets/specify-rendering-options/render_comments.py",
    "rendering-basics/render-spreadsheets/specify-rendering-options/set_worksheet_margins.py",
    "rendering-basics/render-presentations/render_presentation_to_html.py",
    "rendering-basics/render-presentations/render_presentation_to_html_external.py",
    "rendering-basics/render-presentations/render_presentation_to_pdf.py",
    "rendering-basics/render-presentations/render_presentation_to_png.py",
    "rendering-basics/render-presentations/render_presentation_to_jpg.py",
    "rendering-basics/render-presentations/render_presentation_with_hidden_slides.py",
    "rendering-basics/render-presentations/render_presentation_with_comments.py",
    "rendering-basics/render-presentations/render_presentation_with_notes.py",
    "rendering-basics/render-visio-documents/render_visio_to_html.py",
    "rendering-basics/render-visio-documents/render_visio_to_html_external.py",
    "rendering-basics/render-visio-documents/render_visio_to_pdf.py",
    "rendering-basics/render-visio-documents/render_visio_to_png.py",
    "rendering-basics/render-visio-documents/render_visio_to_jpg.py",
    "rendering-basics/render-visio-documents/render_visio_shapes_only.py",
    "rendering-basics/render-ms-project-files/render_project_to_html.py",
    "rendering-basics/render-ms-project-files/render_project_to_html_external.py",
    "rendering-basics/render-ms-project-files/render_project_to_pdf.py",
    "rendering-basics/render-ms-project-files/render_project_to_png.py",
    "rendering-basics/render-ms-project-files/render_project_to_jpg.py",
    "rendering-basics/render-ms-project-files/get_project_info.py",
    "rendering-basics/render-ms-project-files/render_project_with_page_size.py",
    "rendering-basics/render-ms-project-files/render_project_with_time_unit.py",
    "rendering-basics/render-ms-project-files/render_project_with_notes.py",
    "rendering-basics/render-ebooks/render_ebook_to_html.py",
    "rendering-basics/render-ebooks/render_ebook_to_html_external.py",
    "rendering-basics/render-ebooks/render_ebook_to_pdf.py",
    "rendering-basics/render-ebooks/render_ebook_to_png.py",
    "rendering-basics/render-ebooks/render_ebook_to_jpg.py",
    "rendering-basics/render-web-documents/render_web_to_pdf.py",
    "rendering-basics/render-web-documents/render_web_to_png.py",
    "rendering-basics/render-web-documents/render_web_to_jpg.py",
    "rendering-basics/render-web-documents/render_chm_to_html.py",
    "rendering-basics/render-web-documents/render_chm_to_html_external.py",
    "rendering-basics/render-text-files/render_text_with_load_options.py",
    "rendering-basics/render-text-files/render_text_to_html.py",
    "rendering-basics/render-text-files/render_text_to_html_external.py",
    "rendering-basics/render-text-files/render_text_to_single_html.py",
    "rendering-basics/render-text-files/render_text_to_pdf.py",
    "rendering-basics/render-text-files/render_text_to_png.py",
    "rendering-basics/render-text-files/render_text_to_jpg.py",
    "rendering-basics/render-xml-documents/load_xml_document.py",
    "rendering-basics/render-xml-documents/load_xml_with_encoding.py",
    "rendering-basics/render-xml-documents/render_xml_to_html.py",
    "rendering-basics/render-xml-documents/render_xml_to_pdf.py",
    "rendering-basics/render-xml-documents/render_xml_to_images.py",
    "rendering-basics/render-xml-documents/get_xml_view_info.py",
    "rendering-basics/render-images/render_image_to_html.py",
    "rendering-basics/render-images/render_image_to_html_external.py",
    "rendering-basics/render-images/render_image_to_pdf.py",
    "rendering-basics/render-images/render_image_to_png.py",
    "rendering-basics/render-images/render_image_to_jpg.py",
    "rendering-basics/render-images/render_psd_with_custom_fonts.py",
    "rendering-basics/render-email-messages/render_email_to_html.py",
    "rendering-basics/render-email-messages/render_email_to_html_external.py",
    "rendering-basics/render-email-messages/render_email_to_pdf.py",
    "rendering-basics/render-email-messages/render_email_to_png.py",
    "rendering-basics/render-email-messages/render_email_to_jpg.py",
    "rendering-basics/render-email-messages/render_email_with_page_size.py",
    "rendering-basics/render-email-messages/render_email_with_datetime_format.py",
    "rendering-basics/render-outlook-data-files/render_outlook_to_html.py",
    "rendering-basics/render-outlook-data-files/render_outlook_to_pdf.py",
    "rendering-basics/render-outlook-data-files/render_outlook_to_png.py",
    "rendering-basics/render-outlook-data-files/render_outlook_to_jpg.py",
    "rendering-basics/render-outlook-data-files/render_outlook_specific_folder.py",
    "rendering-basics/render-outlook-data-files/render_outlook_with_max_items.py",
    "rendering-basics/render-outlook-data-files/render_outlook_with_filters.py",
    "rendering-basics/render-lotus-notes-files/render_nsf_to_html.py",
    "rendering-basics/render-lotus-notes-files/render_nsf_to_pdf.py",
    "rendering-basics/render-lotus-notes-files/render_nsf_to_png.py",
    "rendering-basics/render-lotus-notes-files/render_nsf_to_jpg.py",
    "rendering-basics/render-lotus-notes-files/render_nsf_with_max_items.py",
    "rendering-basics/render-lotus-notes-files/render_nsf_with_filters.py",
    "rendering-basics/render-archive-files/render_archive_to_html.py",
    "rendering-basics/render-archive-files/render_archive_to_single_html.py",
    "rendering-basics/render-archive-files/render_archive_to_pdf.py",
    "rendering-basics/render-archive-files/render_archive_to_png.py",
    "rendering-basics/render-archive-files/render_archive_to_jpg.py",
    "rendering-basics/render-archive-files/render_specific_archive_folder.py",
    "rendering-basics/render-archive-files/render_archive_with_custom_filename.py",
    "rendering-basics/render-cad-documents/render-cad-documents/render_cad_to_html.py",
    "rendering-basics/render-cad-documents/render-cad-documents/render_cad_to_html_external.py",
    "rendering-basics/render-cad-documents/render-cad-documents/render_cad_to_pdf.py",
    "rendering-basics/render-cad-documents/render-cad-documents/render_cad_to_png.py",
    "rendering-basics/render-cad-documents/render-cad-documents/render_cad_to_jpg.py",
    "rendering-basics/render-cad-documents/render-cad-documents/get_cad_info.py",
    "rendering-basics/render-cad-documents/render-cad-documents/render_all_layouts.py",
    "rendering-basics/render-cad-documents/render-cad-documents/render_specific_layout.py",
    "rendering-basics/render-cad-documents/render-cad-documents/render_specific_layers.py",
    "rendering-basics/render-cad-documents/render-cad-documents/render_layers_to_html.py",
    "rendering-basics/render-cad-documents/specify-rendering-options/set_background_color.py",
    "rendering-basics/render-cad-documents/specify-rendering-options/set_image_size.py",
    "rendering-basics/render-cad-documents/specify-rendering-options/apply_pc3_file.py",
    "rendering-basics/render-cad-documents/specify-rendering-options/split_drawing_into_tiles.py",
    "rendering-basics/render-cad-documents/specify-rendering-options/enable_performance_mode.py",
    "developer-guide/loading-documents/load-document-from-local-disk/load_document_from_local_disk.py",
    "developer-guide/loading-documents/load-document-from-stream/load_document_from_stream.py",
    "developer-guide/loading-documents/load-document-from-url/load_document_from_url.py",
    "developer-guide/rendering-documents/rendering-to-pdf/optimization-pdf-options/optimization-pdf-for-web/optimize_pdf_for_web.py",
    "developer-guide/rendering-documents/rendering-to-pdf/optimization-pdf-options/optimize-content/optimization-pdf-remove-annotations/remove_annotations.py",
    "developer-guide/rendering-documents/rendering-to-pdf/optimization-pdf-options/optimize-images/optimization-pdf-reduce-image-quality/reduce_image_quality.py",
    "developer-guide/rendering-documents/rendering-to-pdf/reorder-pages/reorder_pages.py",
    "developer-guide/rendering-documents/rendering-to-pdf/optimization-pdf-options/optimization-pdf-resources/optimize_pdf_resources.py",
    "developer-guide/rendering-documents/rendering-to-pdf/optimization-pdf-options/optimize-content/optimization-pdf-remove-fields/remove_form_fields.py",
    "developer-guide/rendering-documents/rendering-to-pdf/optimization-pdf-options/optimize-fonts/optimization-pdf-subset-fonts/subset_fonts.py",
    "developer-guide/rendering-documents/rendering-to-pdf/optimization-pdf-options/optimize-images/optimization-pdf-set-max-resolution/set_max_resolution.py",
    "developer-guide/rendering-documents/rendering-to-pdf/protect-pdf-document/protect_pdf_document.py",
    "developer-guide/rendering-documents/_index/render_document_to_png.py",
    "developer-guide/rendering-documents/_index/render_specific_pages.py",
    "developer-guide/rendering-documents/rendering-to-pdf/adjust-jpeg-images-quality/adjust_jpeg_quality.py",
    "developer-guide/rendering-documents/rendering-to-pdf/optimization-pdf-options/optimization-pdf-spreadsheets/optimize_spreadsheets.py",
    "developer-guide/rendering-documents/rendering-to-pdf/optimization-pdf-options/optimize-images/optimization-pdf-convert-grayscale/convert_to_grayscale.py",
    "developer-guide/rendering-documents/rendering-to-pdf/set-image-size-limits-when-rendering-to-pdf/set_image_size_limits.py",
    "developer-guide/rendering-documents/add-text-watermark/add_text_watermark.py",
    "developer-guide/rendering-documents/rendering-to-pdf/optimization-pdf-options/pdf-remove-unused-resources/remove_unused_resources.py",
    "developer-guide/rendering-documents/rendering-to-html/_index/render_to_html_external.py",
    "developer-guide/rendering-documents/rendering-to-html/_index/render_to_html_embedded.py",
    "developer-guide/rendering-documents/rendering-to-pdf/_index/render_to_pdf.py",
    "developer-guide/rendering-documents/save-output-to-stream/render_png_pages_to_memory.py",
    "developer-guide/rendering-documents/save-output-to-stream/render_pdf_to_memory.py",
    "developer-guide/rendering-documents/save-output-to-stream/render_html_to_memory.py",
    "developer-guide/rendering-documents/cancel-rendering/cancel_after_time_limit.py",
    "developer-guide/rendering-documents/cancel-rendering/cancel_after_two_pages.py",
    "developer-guide/rendering-documents/cancel-rendering/render_with_time_limit.py",
    "developer-guide/get-document-info/get_file_type_and_pages_count.py",
    "developer-guide/get-document-info/get_pdf_info.py",
    "developer-guide/get-document-info/get_archive_info.py",
    "developer-guide/get-document-info/get_cad_info.py",
    "developer-guide/get-document-info/get_outlook_info.py",
    "developer-guide/get-document-info/get_project_info.py",
    "developer-guide/processing-attachments/how-to-extract-and-save-attachments/extract_and_save_attachments.py",
    "developer-guide/logging-and-diagnostics/write_logs_to_console.py",
    "developer-guide/logging-and-diagnostics/write_logs_to_file.py",
    "developer-guide/threads-and-processes/render_in_threads.py",
    "developer-guide/threads-and-processes/render_in_processes.py",
    "_index/quick-example.py",
    "product-overview/quick_example.py",
]

# Examples whose formats render on Windows only; skipped elsewhere.
WINDOWS_ONLY = {"render_psd_with_custom_fonts"}

print_intro()
announce_license()

base_dir = os.path.dirname(os.path.abspath(__file__))
passed = 0
failed = 0

for example in examples:
    if sys.platform != "win32" and os.path.splitext(os.path.basename(example))[0] in WINDOWS_ONLY:
        print(YELLOW + "Skipping " + example + ": its format renders on Windows only" + RESET + "\n")
        continue
    print(YELLOW + "Running " + example + "..." + RESET)
    try:
        run_example(base_dir, example)
        print(GREEN + "Completed " + example + RESET + "\n")
        passed += 1
    except Exception as e:
        print(RED + "Error in {}: {}: {}".format(example, type(e).__name__, e) + RESET + "\n")
        failed += 1

print("\n{}Passed: {}{}  {}Failed: {}{}  Total: {}".format(GREEN, passed, RESET, RED, failed, RESET, passed + failed))

sys.exit(1 if failed else 0)

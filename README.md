# PDF Merger

A Python application to combine multiple PDF files into a single PDF document. Includes both command-line interface (CLI) and graphical user interface (GUI).

## Features

- ✅ Merge multiple PDF files into one
- ✅ Command-line interface for automation
- ✅ User-friendly GUI with drag-and-drop ordering
- ✅ Reorder files before merging
- ✅ Support for batch processing
- ✅ Cross-platform (Windows, macOS, Linux)

## Installation

1. Install Python 3.7 or higher

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Graphical User Interface (GUI)

Launch the GUI application:
```bash
python gui.py
```

Features:
- Click "Add PDF Files" to select PDF files
- Reorder files using "Move Up" and "Move Down" buttons
- Remove unwanted files with "Remove Selected"
- Click "Merge PDFs" to combine and save

### Command-Line Interface (CLI)

Merge PDFs from the command line:
```bash
python cli.py file1.pdf file2.pdf file3.pdf -o merged.pdf
```

Using wildcards:
```bash
python cli.py *.pdf -o output.pdf
```

Merge files from a directory:
```bash
python cli.py input/*.pdf -o combined.pdf
```

### Python API

Use the PDF merger in your own Python scripts:

```python
from pdf_merger import merge_pdfs

# Simple merge
pdf_files = ['file1.pdf', 'file2.pdf', 'file3.pdf']
merge_pdfs(pdf_files, 'output.pdf')

# Or use the class for more control
from pdf_merger import PDFMerger

merger = PDFMerger()
merger.add_pdf('file1.pdf')
merger.add_pdf('file2.pdf')
merger.merge('output.pdf')
```

## Requirements

- Python 3.7+
- PyPDF2 3.0.1+

## File Structure

```
PdfMerger/
├── pdf_merger.py    # Core PDF merging functionality
├── cli.py           # Command-line interface
├── gui.py           # Graphical user interface
├── requirements.txt # Python dependencies
└── README.md        # Documentation
```

## Examples

### Example 1: Merge reports
```bash
python cli.py report_q1.pdf report_q2.pdf report_q3.pdf report_q4.pdf -o annual_report.pdf
```

### Example 2: Combine all PDFs in a folder
```bash
python cli.py documents/*.pdf -o combined_documents.pdf
```

### Example 3: Using the GUI
1. Run `python gui.py`
2. Click "Add PDF Files" and select your PDFs
3. Arrange them in the desired order using the move buttons
4. Click "Merge PDFs" and choose where to save

## Troubleshooting

**Issue**: "No module named 'PyPDF2'"
- **Solution**: Run `pip install -r requirements.txt`

**Issue**: "Permission denied" error when saving
- **Solution**: Make sure you have write permissions for the output directory

**Issue**: GUI doesn't open
- **Solution**: Ensure tkinter is installed (it comes with most Python installations)

## License

MIT License - Feel free to use and modify as needed.

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.

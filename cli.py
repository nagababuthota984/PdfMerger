"""
Command-line interface for PDF Merger
"""
import argparse
import sys
from pathlib import Path
from pdf_merger import merge_pdfs


def main():
    parser = argparse.ArgumentParser(
        description='Merge multiple PDF files into a single PDF',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py file1.pdf file2.pdf file3.pdf -o merged.pdf
  python cli.py *.pdf -o output.pdf
  python cli.py input/*.pdf -o combined.pdf
        """
    )
    
    parser.add_argument(
        'input_files',
        nargs='+',
        help='PDF files to merge (supports wildcards)'
    )
    
    parser.add_argument(
        '-o', '--output',
        required=True,
        help='Output file path for the merged PDF'
    )
    
    args = parser.parse_args()
    
    # Collect all PDF files
    pdf_files = []
    for pattern in args.input_files:
        path = Path(pattern)
        if path.exists():
            if path.is_file() and path.suffix.lower() == '.pdf':
                pdf_files.append(str(path))
        else:
            # Try to expand wildcards
            parent = path.parent if path.parent.exists() else Path('.')
            matches = list(parent.glob(path.name))
            pdf_files.extend([str(f) for f in matches if f.suffix.lower() == '.pdf'])
    
    if not pdf_files:
        print("Error: No PDF files found!")
        sys.exit(1)
    
    # Remove duplicates while preserving order
    pdf_files = list(dict.fromkeys(pdf_files))
    
    print(f"Found {len(pdf_files)} PDF file(s):")
    for i, file in enumerate(pdf_files, 1):
        print(f"  {i}. {file}")
    print()
    
    # Merge PDFs
    success = merge_pdfs(pdf_files, args.output)
    
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()

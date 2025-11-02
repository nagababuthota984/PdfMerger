"""
PDF Merger - Core functionality for merging PDF files
"""
from PyPDF2 import PdfMerger
import os
from pathlib import Path
from typing import List, Union


class PDFMerger:
    """A class to handle PDF merging operations."""
    
    def __init__(self):
        self.merger = PdfMerger()
    
    def add_pdf(self, pdf_path: Union[str, Path]) -> bool:
        """
        Add a PDF file to the merger.
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            if not os.path.exists(pdf_path):
                raise FileNotFoundError(f"File not found: {pdf_path}")
            
            if not str(pdf_path).lower().endswith('.pdf'):
                raise ValueError(f"Not a PDF file: {pdf_path}")
            
            self.merger.append(pdf_path)
            return True
        except Exception as e:
            print(f"Error adding {pdf_path}: {str(e)}")
            return False
    
    def add_multiple_pdfs(self, pdf_paths: List[Union[str, Path]]) -> int:
        """
        Add multiple PDF files to the merger.
        
        Args:
            pdf_paths: List of paths to PDF files
            
        Returns:
            int: Number of files successfully added
        """
        success_count = 0
        for pdf_path in pdf_paths:
            if self.add_pdf(pdf_path):
                success_count += 1
        return success_count
    
    def merge(self, output_path: Union[str, Path]) -> bool:
        """
        Merge all added PDFs and save to output file.
        
        Args:
            output_path: Path where the merged PDF will be saved
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Ensure output directory exists
            output_dir = os.path.dirname(output_path)
            if output_dir and not os.path.exists(output_dir):
                os.makedirs(output_dir)
            
            # Write merged PDF
            self.merger.write(output_path)
            self.merger.close()
            return True
        except Exception as e:
            print(f"Error merging PDFs: {str(e)}")
            return False
    
    def reset(self):
        """Reset the merger to start fresh."""
        self.merger.close()
        self.merger = PdfMerger()


def merge_pdfs(pdf_files: List[Union[str, Path]], output_file: Union[str, Path]) -> bool:
    """
    Convenience function to merge multiple PDFs in one call.
    
    Args:
        pdf_files: List of PDF file paths to merge
        output_file: Path for the output merged PDF
        
    Returns:
        bool: True if successful, False otherwise
    """
    merger = PDFMerger()
    
    print(f"Merging {len(pdf_files)} PDF files...")
    added = merger.add_multiple_pdfs(pdf_files)
    print(f"Successfully added {added}/{len(pdf_files)} files")
    
    if added == 0:
        print("No files to merge!")
        return False
    
    print(f"Saving merged PDF to: {output_file}")
    success = merger.merge(output_file)
    
    if success:
        print(f"✓ Successfully created {output_file}")
    else:
        print("✗ Failed to create merged PDF")
    
    return success

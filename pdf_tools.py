"""
PDF Tools Module
Provides utilities for PDF manipulation including combining, rearranging, splitting, and rotating.
"""

import os
from pathlib import Path
from typing import List, Optional, Tuple
from pypdf import PdfReader, PdfWriter


def parse_page_range(page_spec: str, total_pages: int) -> List[int]:
    """
    Parse page specification string into list of page numbers (0-indexed).

    Examples:
        "1,3,5" -> [0, 2, 4]
        "1-5" -> [0, 1, 2, 3, 4]
        "1,3-5,7" -> [0, 2, 3, 4, 6]
        "1-" -> [0, 1, 2, ... total_pages-1]

    Args:
        page_spec: Page specification string (1-indexed)
        total_pages: Total number of pages in document

    Returns:
        List of page numbers (0-indexed)
    """
    pages = []
    parts = page_spec.split(',')

    for part in parts:
        part = part.strip()
        if '-' in part:
            # Range
            start, end = part.split('-', 1)
            start = int(start) if start else 1
            end = int(end) if end else total_pages
            pages.extend(range(start - 1, end))
        else:
            # Single page
            pages.append(int(part) - 1)

    return pages


def combine_pdfs(input_files: List[str], output_file: str) -> None:
    """
    Combine multiple PDF files into one.

    Args:
        input_files: List of input PDF file paths
        output_file: Output PDF file path
    """
    if not input_files:
        raise ValueError("No input files provided")

    writer = PdfWriter()

    for pdf_file in input_files:
        if not os.path.exists(pdf_file):
            raise FileNotFoundError(f"File not found: {pdf_file}")

        reader = PdfReader(pdf_file)
        for page in reader.pages:
            writer.add_page(page)

    with open(output_file, 'wb') as output:
        writer.write(output)

    print(f"✓ Combined {len(input_files)} PDFs into {output_file}")


def rearrange_pages(input_file: str, page_order: str, output_file: str) -> None:
    """
    Rearrange pages in a PDF according to specified order.

    Args:
        input_file: Input PDF file path
        page_order: Page order specification (e.g., "1,3,2,4-10")
        output_file: Output PDF file path
    """
    if not os.path.exists(input_file):
        raise FileNotFoundError(f"File not found: {input_file}")

    reader = PdfReader(input_file)
    total_pages = len(reader.pages)

    # Parse page order
    pages = parse_page_range(page_order, total_pages)

    # Validate page numbers
    for page_num in pages:
        if page_num < 0 or page_num >= total_pages:
            raise ValueError(f"Invalid page number: {page_num + 1} (total pages: {total_pages})")

    writer = PdfWriter()
    for page_num in pages:
        writer.add_page(reader.pages[page_num])

    with open(output_file, 'wb') as output:
        writer.write(output)

    print(f"✓ Rearranged {len(pages)} pages from {input_file} to {output_file}")


def split_pdf(input_file: str, page_range: Optional[str] = None,
              output_file: Optional[str] = None, split_all: bool = False) -> None:
    """
    Split PDF by extracting specific pages or splitting into individual pages.

    Args:
        input_file: Input PDF file path
        page_range: Page range to extract (e.g., "1-5,7,9-12")
        output_file: Output PDF file path (required if not split_all)
        split_all: If True, split into individual pages
    """
    if not os.path.exists(input_file):
        raise FileNotFoundError(f"File not found: {input_file}")

    reader = PdfReader(input_file)
    total_pages = len(reader.pages)

    if split_all:
        # Split into individual pages
        base_name = Path(input_file).stem
        output_dir = Path(input_file).parent

        for i, page in enumerate(reader.pages):
            writer = PdfWriter()
            writer.add_page(page)

            output_path = output_dir / f"{base_name}_page_{i+1}.pdf"
            with open(output_path, 'wb') as output:
                writer.write(output)

        print(f"✓ Split {input_file} into {total_pages} individual pages")

    else:
        # Extract specific pages
        if not page_range:
            raise ValueError("page_range is required when split_all is False")
        if not output_file:
            raise ValueError("output_file is required when split_all is False")

        pages = parse_page_range(page_range, total_pages)

        # Validate page numbers
        for page_num in pages:
            if page_num < 0 or page_num >= total_pages:
                raise ValueError(f"Invalid page number: {page_num + 1} (total pages: {total_pages})")

        writer = PdfWriter()
        for page_num in pages:
            writer.add_page(reader.pages[page_num])

        with open(output_file, 'wb') as output:
            writer.write(output)

        print(f"✓ Extracted {len(pages)} pages from {input_file} to {output_file}")


def rotate_pages(input_file: str, rotation: int, output_file: str,
                page_range: Optional[str] = None) -> None:
    """
    Rotate pages in a PDF.

    Args:
        input_file: Input PDF file path
        rotation: Rotation angle (90, 180, 270, or -90, -180, -270)
        output_file: Output PDF file path
        page_range: Optional page range to rotate (e.g., "1-5,7"). If None, rotates all pages.
    """
    if not os.path.exists(input_file):
        raise FileNotFoundError(f"File not found: {input_file}")

    if rotation not in [90, 180, 270, -90, -180, -270]:
        raise ValueError("Rotation must be 90, 180, 270, -90, -180, or -270 degrees")

    reader = PdfReader(input_file)
    total_pages = len(reader.pages)

    # Determine which pages to rotate
    if page_range:
        pages_to_rotate = set(parse_page_range(page_range, total_pages))
        # Validate page numbers
        for page_num in pages_to_rotate:
            if page_num < 0 or page_num >= total_pages:
                raise ValueError(f"Invalid page number: {page_num + 1} (total pages: {total_pages})")
    else:
        pages_to_rotate = set(range(total_pages))

    writer = PdfWriter()
    for i, page in enumerate(reader.pages):
        if i in pages_to_rotate:
            page.rotate(rotation)
        writer.add_page(page)

    with open(output_file, 'wb') as output:
        writer.write(output)

    if page_range:
        print(f"✓ Rotated {len(pages_to_rotate)} pages by {rotation}° in {output_file}")
    else:
        print(f"✓ Rotated all pages by {rotation}° in {output_file}")

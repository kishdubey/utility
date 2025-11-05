#!/usr/bin/env python3
"""
Mac Utility Tools - Command Line Interface
A collection of useful utilities for PDF manipulation and YouTube downloading.
"""

import sys
import click
from pathlib import Path

# Import our tool modules
import pdf_tools
import youtube_tools


@click.group()
@click.version_option(version='1.0.0')
def cli():
    """Mac Utility Tools - PDF manipulation and YouTube downloading utilities."""
    pass


# ============================================================================
# PDF Commands
# ============================================================================

@cli.group()
def pdf():
    """PDF manipulation tools."""
    pass


@pdf.command()
@click.argument('input_files', nargs=-1, required=True, type=click.Path(exists=True))
@click.option('-o', '--output', required=True, help='Output PDF file')
def combine(input_files, output):
    """Combine multiple PDF files into one.

    Example:
        utility.py pdf combine file1.pdf file2.pdf file3.pdf -o merged.pdf
    """
    try:
        pdf_tools.combine_pdfs(list(input_files), output)
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@pdf.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('-p', '--pages', required=True, help='Page order (e.g., "1,3,2,4-10")')
@click.option('-o', '--output', required=True, help='Output PDF file')
def rearrange(input_file, pages, output):
    """Rearrange pages in a PDF.

    Page specification examples:
        "1,3,5" - Pages 1, 3, and 5
        "1-5" - Pages 1 through 5
        "1,3-5,7" - Pages 1, 3, 4, 5, and 7
        "5,1-4,6-" - Page 5, then 1-4, then 6 to end

    Example:
        utility.py pdf rearrange input.pdf -p "5,1-4,6-" -o output.pdf
    """
    try:
        pdf_tools.rearrange_pages(input_file, pages, output)
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@pdf.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('-p', '--pages', help='Page range to extract (e.g., "1-5,7")')
@click.option('-o', '--output', help='Output PDF file')
@click.option('--split-all', is_flag=True, help='Split into individual pages')
def split(input_file, pages, output, split_all):
    """Split or extract pages from a PDF.

    Examples:
        Extract specific pages:
            utility.py pdf split input.pdf -p "1-5" -o output.pdf

        Split into individual pages:
            utility.py pdf split input.pdf --split-all
    """
    try:
        pdf_tools.split_pdf(input_file, pages, output, split_all)
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@pdf.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('-r', '--rotation', required=True, type=int,
              help='Rotation angle (90, 180, 270, -90, -180, -270)')
@click.option('-p', '--pages', help='Page range to rotate (e.g., "1-5"). If not specified, rotates all pages.')
@click.option('-o', '--output', required=True, help='Output PDF file')
def rotate(input_file, rotation, pages, output):
    """Rotate pages in a PDF.

    Examples:
        Rotate all pages 90 degrees clockwise:
            utility.py pdf rotate input.pdf -r 90 -o output.pdf

        Rotate specific pages:
            utility.py pdf rotate input.pdf -r 90 -p "1,3,5" -o output.pdf
    """
    try:
        pdf_tools.rotate_pages(input_file, rotation, output, pages)
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


# ============================================================================
# YouTube Commands
# ============================================================================

@cli.group()
def youtube():
    """YouTube download tools."""
    pass


@youtube.command()
@click.argument('url')
@click.option('--format', 'format_type', type=click.Choice(['mp4', 'mp3'], case_sensitive=False),
              default='mp4', help='Download format (default: mp4)')
@click.option('--quality', help='Video quality (e.g., "720p", "1080p", "best", "worst")')
@click.option('-o', '--output', help='Output directory')
def video(url, format_type, quality, output):
    """Download a single YouTube video.

    Examples:
        Download as MP4:
            utility.py youtube video <url> --format mp4

        Download as MP3:
            utility.py youtube video <url> --format mp3

        Download with specific quality:
            utility.py youtube video <url> --format mp4 --quality 720p

        Download to specific directory:
            utility.py youtube video <url> --format mp4 -o ~/Downloads
    """
    try:
        youtube_tools.download_video(url, format_type.lower(), quality, output)
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@youtube.command()
@click.argument('url')
@click.option('--format', 'format_type', type=click.Choice(['mp4', 'mp3'], case_sensitive=False),
              default='mp4', help='Download format (default: mp4)')
@click.option('--quality', help='Video quality (e.g., "720p", "1080p", "best", "worst")')
@click.option('-o', '--output', help='Output directory')
def playlist(url, format_type, quality, output):
    """Download a YouTube playlist.

    Examples:
        Download playlist as MP4:
            utility.py youtube playlist <url> --format mp4

        Download playlist as MP3:
            utility.py youtube playlist <url> --format mp3

        Download to specific directory:
            utility.py youtube playlist <url> --format mp4 -o ~/Music/Playlists
    """
    try:
        youtube_tools.download_playlist(url, format_type.lower(), quality, output)
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@youtube.command()
@click.argument('url')
def info(url):
    """Get information about a YouTube video or playlist.

    Example:
        utility.py youtube info <url>
    """
    try:
        info = youtube_tools.get_video_info(url)

        if 'entries' in info:
            # Playlist
            click.echo(f"Type: Playlist")
            click.echo(f"Title: {info.get('title', 'Unknown')}")
            click.echo(f"Uploader: {info.get('uploader', 'Unknown')}")
            video_count = len([e for e in info['entries'] if e is not None])
            click.echo(f"Videos: {video_count}")
        else:
            # Single video
            click.echo(f"Type: Video")
            click.echo(f"Title: {info.get('title', 'Unknown')}")
            click.echo(f"Uploader: {info.get('uploader', 'Unknown')}")
            click.echo(f"Duration: {info.get('duration', 'Unknown')} seconds")
            click.echo(f"Views: {info.get('view_count', 'Unknown')}")

    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


if __name__ == '__main__':
    cli()

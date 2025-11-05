"""
YouTube Tools Module
Provides utilities for downloading YouTube videos and playlists in various formats.
"""

import os
import sys
from pathlib import Path
from typing import Optional
import yt_dlp


def get_format_options(format_type: str, quality: Optional[str] = None) -> dict:
    """
    Get yt-dlp format options based on desired format type.

    Args:
        format_type: 'mp4' or 'mp3'
        quality: Quality specification (e.g., '720p', 'best', 'worst')

    Returns:
        Dictionary of yt-dlp options
    """
    if format_type == 'mp3':
        return {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'outtmpl': '%(title)s.%(ext)s',
        }
    elif format_type == 'mp4':
        if quality == 'best':
            format_spec = 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'
        elif quality == 'worst':
            format_spec = 'worstvideo[ext=mp4]+worstaudio[ext=m4a]/worst[ext=mp4]/worst'
        elif quality and quality.endswith('p'):
            # Specific resolution like 720p, 1080p
            height = quality[:-1]
            format_spec = f'bestvideo[height<={height}][ext=mp4]+bestaudio[ext=m4a]/best[height<={height}][ext=mp4]/best'
        else:
            format_spec = 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'

        return {
            'format': format_spec,
            'outtmpl': '%(title)s.%(ext)s',
            'merge_output_format': 'mp4',
        }
    else:
        raise ValueError(f"Unsupported format: {format_type}. Use 'mp4' or 'mp3'.")


def download_video(url: str, format_type: str = 'mp4',
                   quality: Optional[str] = None,
                   output_dir: Optional[str] = None) -> None:
    """
    Download a single YouTube video.

    Args:
        url: YouTube video URL
        format_type: Download format ('mp4' or 'mp3')
        quality: Quality specification (e.g., '720p', 'best', 'worst')
        output_dir: Output directory path (defaults to current directory)
    """
    ydl_opts = get_format_options(format_type, quality)

    if output_dir:
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        ydl_opts['outtmpl'] = str(output_path / ydl_opts['outtmpl'])

    # Add progress hooks
    ydl_opts['progress_hooks'] = [progress_hook]
    ydl_opts['quiet'] = False
    ydl_opts['no_warnings'] = False

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Downloading video as {format_type.upper()}...")
            info = ydl.extract_info(url, download=True)
            title = info.get('title', 'Unknown')
            print(f"✓ Downloaded: {title}")
    except Exception as e:
        print(f"✗ Error downloading video: {e}", file=sys.stderr)
        sys.exit(1)


def download_playlist(url: str, format_type: str = 'mp4',
                     quality: Optional[str] = None,
                     output_dir: Optional[str] = None) -> None:
    """
    Download a YouTube playlist.

    Args:
        url: YouTube playlist URL
        format_type: Download format ('mp4' or 'mp3')
        quality: Quality specification (e.g., '720p', 'best', 'worst')
        output_dir: Output directory path (defaults to current directory)
    """
    ydl_opts = get_format_options(format_type, quality)

    # Modify output template for playlists to include playlist name and index
    if output_dir:
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        base_template = '%(playlist_index)s - %(title)s.%(ext)s'
        ydl_opts['outtmpl'] = str(output_path / base_template)
    else:
        ydl_opts['outtmpl'] = '%(playlist_index)s - %(title)s.%(ext)s'

    # Add progress hooks
    ydl_opts['progress_hooks'] = [progress_hook]
    ydl_opts['quiet'] = False
    ydl_opts['no_warnings'] = False
    ydl_opts['ignoreerrors'] = True  # Continue on errors in playlist

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Downloading playlist as {format_type.upper()}...")
            info = ydl.extract_info(url, download=False)

            if 'entries' in info:
                playlist_title = info.get('title', 'Unknown Playlist')
                video_count = len([e for e in info['entries'] if e is not None])
                print(f"Playlist: {playlist_title}")
                print(f"Videos to download: {video_count}\n")

                # Download the playlist
                ydl.download([url])
                print(f"\n✓ Downloaded playlist: {playlist_title}")
            else:
                print("✗ Not a valid playlist URL", file=sys.stderr)
                sys.exit(1)

    except Exception as e:
        print(f"✗ Error downloading playlist: {e}", file=sys.stderr)
        sys.exit(1)


def progress_hook(d):
    """Progress hook for yt-dlp to show download progress."""
    if d['status'] == 'downloading':
        # Simple progress indicator
        percent = d.get('_percent_str', 'N/A')
        speed = d.get('_speed_str', 'N/A')
        eta = d.get('_eta_str', 'N/A')
        print(f"\rDownloading: {percent} at {speed} ETA: {eta}", end='', flush=True)
    elif d['status'] == 'finished':
        print("\r" + " " * 80, end='\r')  # Clear the line
        filename = os.path.basename(d['filename'])
        print(f"Downloaded: {filename}")


def get_video_info(url: str) -> dict:
    """
    Get information about a YouTube video or playlist.

    Args:
        url: YouTube video or playlist URL

    Returns:
        Dictionary containing video/playlist information
    """
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'extract_flat': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return info
    except Exception as e:
        print(f"✗ Error getting video info: {e}", file=sys.stderr)
        sys.exit(1)

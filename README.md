# Mac Utility Tools

A collection of useful command-line utilities for Mac to handle common tasks.

## Features

### PDF Tools
- **Combine PDFs**: Merge multiple PDF files into one
- **Rearrange Pages**: Reorder pages in a PDF
- **Split PDF**: Extract specific pages or split into multiple files
- **Rotate Pages**: Rotate pages in a PDF

### YouTube Tools
- **Download Playlists**: Download entire YouTube playlists
- **MP4 Download**: Download videos in MP4 format
- **MP3 Download**: Download audio only in MP3 format
- **Single Video**: Download individual videos

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. Clone or download this repository:
```bash
cd /path/to/utility
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

3. (Optional) Make scripts executable:
```bash
chmod +x utility.py
```

## Usage

### PDF Tools

#### Combine PDFs
```bash
python utility.py pdf combine file1.pdf file2.pdf file3.pdf -o merged.pdf
```

#### Rearrange Pages
```bash
# Rearrange to pages 1,3,2,4-10
python utility.py pdf rearrange input.pdf -p 1,3,2,4-10 -o output.pdf
```

#### Split PDF
```bash
# Extract pages 1-5
python utility.py pdf split input.pdf -p 1-5 -o output.pdf

# Split into individual pages
python utility.py pdf split input.pdf --split-all
```

#### Rotate Pages
```bash
# Rotate all pages 90 degrees clockwise
python utility.py pdf rotate input.pdf -r 90 -o output.pdf

# Rotate specific pages
python utility.py pdf rotate input.pdf -r 90 -p 1,3,5 -o output.pdf
```

### YouTube Tools

#### Download Playlist (MP4)
```bash
python utility.py youtube playlist <playlist-url> --format mp4
```

#### Download Playlist (MP3)
```bash
python utility.py youtube playlist <playlist-url> --format mp3
```

#### Download Single Video
```bash
# Download as MP4
python utility.py youtube video <video-url> --format mp4

# Download as MP3
python utility.py youtube video <video-url> --format mp3
```

#### Advanced Options
```bash
# Specify output directory
python utility.py youtube playlist <url> --format mp4 -o ~/Downloads/MyPlaylist

# Choose quality (best, worst, or specific like 720p)
python utility.py youtube video <url> --format mp4 --quality 720p
```

## Examples

### PDF Examples
```bash
# Combine multiple PDFs
python utility.py pdf combine report1.pdf report2.pdf report3.pdf -o final_report.pdf

# Rearrange pages (move page 5 to position 1)
python utility.py pdf rearrange document.pdf -p 5,1-4,6- -o reordered.pdf

# Extract pages 10-20
python utility.py pdf split large_doc.pdf -p 10-20 -o excerpt.pdf

# Rotate pages 1-3 by 90 degrees
python utility.py pdf rotate scan.pdf -r 90 -p 1-3 -o rotated.pdf
```

### YouTube Examples
```bash
# Download entire playlist as MP3
python utility.py youtube playlist https://www.youtube.com/playlist?list=... --format mp3

# Download video as MP4
python utility.py youtube video https://www.youtube.com/watch?v=... --format mp4

# Download playlist with custom output directory
python utility.py youtube playlist <url> --format mp4 -o ~/Music/Playlists
```

## Troubleshooting

### YouTube Downloads
- If downloads fail, try updating yt-dlp: `pip install -U yt-dlp`
- Some videos may be restricted or require authentication

### PDF Operations
- Ensure input PDFs are not encrypted
- For large PDFs, operations may take longer

## Dependencies

- `pypdf`: PDF manipulation
- `yt-dlp`: YouTube downloading
- `click`: Command-line interface

## License

MIT License - Feel free to use and modify as needed.

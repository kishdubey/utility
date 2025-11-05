# Quick Start Guide

## Installation (5 minutes)

### Option 1: Automatic Setup (Recommended)
```bash
cd /path/to/utility
chmod +x setup.sh
./setup.sh
```

### Option 2: Manual Setup
```bash
cd /path/to/utility
pip3 install -r requirements.txt
chmod +x utility.py
```

## Common Tasks

### PDF Operations

#### Combine PDFs
```bash
python3 utility.py pdf combine file1.pdf file2.pdf file3.pdf -o merged.pdf
```

#### Rearrange Pages
```bash
# Move page 5 to the front
python3 utility.py pdf rearrange document.pdf -p "5,1-4,6-" -o reordered.pdf
```

#### Extract Pages
```bash
# Extract pages 10-20
python3 utility.py pdf split large_doc.pdf -p "10-20" -o excerpt.pdf
```

#### Split into Individual Pages
```bash
python3 utility.py pdf split document.pdf --split-all
```

#### Rotate Pages
```bash
# Rotate all pages 90 degrees
python3 utility.py pdf rotate scan.pdf -r 90 -o rotated.pdf

# Rotate specific pages
python3 utility.py pdf rotate scan.pdf -r 90 -p "1-3" -o rotated.pdf
```

### YouTube Downloads

#### Download Video as MP4
```bash
python3 utility.py youtube video "https://www.youtube.com/watch?v=..." --format mp4
```

#### Download Video as MP3
```bash
python3 utility.py youtube video "https://www.youtube.com/watch?v=..." --format mp3
```

#### Download Entire Playlist as MP3
```bash
python3 utility.py youtube playlist "https://www.youtube.com/playlist?list=..." --format mp3
```

#### Download Playlist to Specific Folder
```bash
python3 utility.py youtube playlist "URL" --format mp4 -o ~/Downloads/MyPlaylist
```

#### Download with Specific Quality
```bash
python3 utility.py youtube video "URL" --format mp4 --quality 720p
```

#### Get Video/Playlist Info
```bash
python3 utility.py youtube info "URL"
```

## Tips

### Create Aliases (Optional)
Add to your `~/.zshrc` or `~/.bash_profile`:

```bash
alias util="python3 /path/to/utility/utility.py"
alias pdf-combine="python3 /path/to/utility/utility.py pdf combine"
alias yt-dl="python3 /path/to/utility/utility.py youtube"
```

Then you can use:
```bash
util pdf combine file1.pdf file2.pdf -o merged.pdf
yt-dl video "URL" --format mp3
```

### YouTube Download Tips
- For playlists, videos are numbered automatically (01 - video title.mp4)
- MP3 downloads are in 192kbps quality
- Use `--quality best` for highest quality video
- Use `--quality 720p` for specific resolution

### PDF Tips
- Page numbers are 1-indexed (first page is 1)
- Use ranges like `1-5` for pages 1 through 5
- Use `5-` to mean "page 5 to end"
- Use `-5` to mean "beginning to page 5"

## Troubleshooting

### YouTube downloads not working
```bash
# Update yt-dlp
pip3 install -U yt-dlp
```

### Permission denied errors
```bash
chmod +x utility.py
chmod +x setup.sh
```

### Module not found errors
```bash
pip3 install -r requirements.txt
```

## Get Help

Show available commands:
```bash
python3 utility.py --help
python3 utility.py pdf --help
python3 utility.py youtube --help
```

Show command usage:
```bash
python3 utility.py pdf combine --help
python3 utility.py youtube video --help
```

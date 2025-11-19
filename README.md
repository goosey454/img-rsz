# Image & Video Resizer

A Python toolkit for batch processing images and videos with configurable output formats, dimensions, and quality settings.

## Features

- **Bulk Image Processing** - Process entire directories with section-based configuration
- **Multi-Format Output** - Generate WebP, PNG, and JPG from single source images
- **Responsive Image Generation** - Create multiple size variants for responsive web design
- **Video Compression** - Resize and compress videos to MP4 and WebM formats
- **Smart Transparency Handling** - Preserves alpha channels where supported
- **EXIF Orientation Correction** - Automatically fixes rotated images

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd img-rsz
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. For video processing, ensure ffmpeg is installed on your system:
```bash
# Ubuntu/Debian
sudo apt-get install ffmpeg

# macOS
brew install ffmpeg

# Windows
# Download from https://ffmpeg.org/download.html
```

## Usage

### Bulk Image Resizer (`resize.py`)

Processes images from `big/` directory to `small/` directory. The subfolder names automatically determine the output dimensions and quality.

```bash
python resize.py
```

**Automatic Folder Naming**

You can now name folders using dimension patterns - no code changes needed! Just create a folder with the right name and drop images in.

**Supported folder naming patterns:**

| Pattern | Example | Result |
|---------|---------|--------|
| `WIDTHxHEIGHT` | `1920x1080` | 1920x1080, default quality (35) |
| `WIDTHxHEIGHT_qQUALITY` | `800x600_q90` | 800x600, quality 90 |
| `WIDTHx_qQUALITY` | `1024x_q75` | Width 1024, maintains aspect ratio, quality 75 |
| `xHEIGHT_qQUALITY` | `x768_q80` | Height 768, maintains aspect ratio, quality 80 |
| `NAME_WIDTHxHEIGHT` | `products_545x545` | 545x545, default quality |
| `NAME_WIDTHxHEIGHT_qQUALITY` | `thumbnails_300x300_q95` | 300x300, quality 95 |

**Directory Structure Example:**
```
big/
├── 1920x1080_q85/          # Auto-parsed: 1920x1080, quality 85
│   └── banner.jpg
├── products_545x545_q35/   # Auto-parsed: 545x545, quality 35
│   └── item.png
├── 800x_q90/               # Auto-parsed: width 800, maintains aspect ratio, quality 90
│   └── photo.jpg
└── headers/                # Named section (legacy, from config.py)
    └── header.png
```

Images are output in three formats: WebP, PNG, and JPG.

**Legacy Named Sections (still supported):**

For backward compatibility, these predefined sections from `config.py` still work:
- `headers`, `products`, `blog-thumbnail`, `backgrounds`, `hero-fullscreen`, etc.
- See `config.py` for the complete list

### Responsive Image Generator (`resize_for_media_query.py`)

Creates multiple size variants from source images for responsive web design.

```bash
python resize_for_media_query.py
```

**Directory Structure:**
```
rsz_for_medQ/
└── hero.png
```

Outputs to `medQ_rszd/` with filenames like `hero_300x1280.webp`, `hero_375x1020.webp`, etc.

**Default sizes** (configurable in script):
- 300x1280
- 375x1020
- 465x865

### Video Resizer (`video_resize.py`)

Resizes and compresses videos to web-optimized formats.

```bash
python video_resize.py
```

Processes videos from `big/` to `small/`, outputting both MP4 (H.264) and WebM (VP9) formats.

**Default settings:**
- Resolution: 1280x720 (720p)
- Bitrate: 800k
- Codecs: libx264 (MP4), libvpx-vp9 (WebM)

## Configuration

### Adding New Image Dimensions (Easy Way)

Just create a folder in `big/` with the dimension pattern in the name:

```bash
# Create a folder for 1920x1080 images at quality 85
mkdir big/1920x1080_q85

# Or with a descriptive name
mkdir big/hero-images_1920x1080_q85

# Drop your images in and run
python resize.py
```

No code changes needed!

### Adding New Image Sections (Legacy Way)

If you prefer named sections without dimensions in the folder name, edit `config.py`:

```python
SECTION_SIZES = {
    "my-section": (1920, 1080),  # width, height (or None for aspect ratio)
    # ...
}

SECTION_QUALITIES = {
    "my-section": 85,  # 0-100
    # ...
}
```

Then create `big/my-section/` and run resize.py.

### Customizing Video Settings

Edit constants in `config.py`:
- `VIDEO_TARGET_RESOLUTION` - Output resolution tuple
- `VIDEO_TARGET_BITRATE` - String like "800k" or "2M"
- `VIDEO_PRESET` - ffmpeg preset: "slow" (better compression) or "fast" (quicker)

### Changing Responsive Sizes

Edit `RESPONSIVE_SIZES` list in `config.py` to add/remove size variants.

## Project Structure

```
img-rsz/
├── resize.py                    # Main bulk image processor
├── resize_for_media_query.py   # Responsive image generator
├── video_resize.py              # Video processor
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── CLAUDE.md                    # AI assistant guidance
├── .gitignore                   # Git ignore patterns
├── venv/                        # Virtual environment (not tracked)
├── big/                         # Input directory (images/videos)
├── small/                       # Output directory (processed media)
├── rsz_for_medQ/               # Input for responsive images
└── medQ_rszd/                  # Output for responsive images
```

## Requirements

- Python 3.10+
- Pillow 10.0.0+
- ffmpeg-python 0.2.0+
- ffmpeg (system installation)

## Tips

- **Quality vs File Size**: Lower quality values (0-100) produce smaller files but reduce visual fidelity. Default is 35.
- **WebP Format**: Generally produces smallest file sizes with good quality
- **PNG Format**: Best for images with transparency or sharp edges
- **JPG Format**: Good for photographs without transparency
- **Folder Naming**: Use dimension patterns in folder names (e.g., `1920x1080_q85`) to avoid editing config files
- **Aspect Ratio**: Use `WIDTHx` or `xHEIGHT` patterns to maintain aspect ratio (e.g., `800x_q90` resizes to width 800)

## License

MIT

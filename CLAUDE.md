# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is a Python-based image and video processing toolkit for batch resizing, optimizing, and converting media files. The repository contains three processing scripts that share a centralized configuration system.

## Architecture

### Core Components

1. **config.py** - Centralized configuration
   - All directory paths, section sizes, quality settings, and processing parameters
   - Single source of truth for all configuration values
   - Import from this file when adding new functionality

2. **utils.py** - Utility functions
   - `parse_folder_name()` - Automatically parses dimensions and quality from folder names
   - Supports patterns like `1920x1080_q85`, `800x_q90`, `products_545x545_q35`
   - Falls back to named sections in config.py for backward compatibility
   - No code changes needed to add new dimensions - just name folders correctly

3. **resize.py** - Main bulk image processing tool
   - Processes images from `big/` directory to `small/` directory
   - Automatically parses dimensions/quality from folder names (via utils.py)
   - Supports both pattern-based names (`1920x1080_q85`) and legacy named sections
   - Outputs three formats per input: WebP, PNG, and JPG
   - Handles EXIF orientation correction and transparency preservation
   - Special handling: if height is None in size tuple, maintains aspect ratio

4. **resize_for_media_query.py** - Responsive image generator
   - Processes images from `rsz_for_medQ/` to `medQ_rszd/` directory
   - Generates multiple size variants for responsive web design
   - Outputs only WebP format with size suffixes (e.g., `image_300x1280.webp`)
   - Maintains aspect ratio with transparent padding when both dimensions specified

5. **video_resize.py** - Video processing tool
   - Uses ffmpeg-python to resize and compress videos
   - Processes from `big/` to `small/` directory
   - Outputs both MP4 (libx264/AAC) and WebM (libvpx-vp9/libvorbis) formats
   - All video settings controlled via config.py

### Key Design Patterns

- **Automatic dimension parsing**: Folder names like `1920x1080_q85` are automatically parsed for dimensions and quality - no code changes needed
- **Centralized configuration**: All settings in config.py prevent duplication and simplify updates
- **Backward compatibility**: Legacy named sections from config.py still work alongside the new pattern-based approach
- **Directory structure preservation**: Scripts maintain input subdirectory structure in output
- **Multi-format output**: Generate multiple formats for maximum compatibility
- **Consistent logging**: resize.py and video_resize.py use Python logging module

## Development Commands

### Setup

```bash
# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running the scripts

```bash
# Activate virtual environment first
source venv/bin/activate

# Run main image resizer (processes big/ → small/)
python resize.py

# Run responsive image generator (processes rsz_for_medQ/ → medQ_rszd/)
python resize_for_media_query.py

# Run video processor (processes big/ → small/)
python video_resize.py
```

## Configuration

### Adding New Image Dimensions (Recommended)

Just create folders with dimension patterns in the name - no code changes needed:

```bash
mkdir big/1920x1080_q85                    # 1920x1080 at quality 85
mkdir big/hero-images_1920x1080_q85       # Same, with descriptive prefix
mkdir big/800x_q90                         # Width 800, maintains aspect ratio
mkdir big/x600_q75                         # Height 600, maintains aspect ratio
```

Supported patterns:
- `WIDTHxHEIGHT` - e.g., `1920x1080` (uses default quality 35)
- `WIDTHxHEIGHT_qQUALITY` - e.g., `800x600_q90`
- `WIDTHx_qQUALITY` - maintains aspect ratio by width
- `xHEIGHT_qQUALITY` - maintains aspect ratio by height
- `NAME_WIDTHxHEIGHT_qQUALITY` - prefix with descriptive name

### Adding Named Sections (Legacy)

For named sections without dimensions in folder name, edit `config.py`:

```python
SECTION_SIZES = {
    "my-section": (1920, 1080),
}

SECTION_QUALITIES = {
    "my-section": 85,
}
```

### Modifying Video Settings

Edit constants in `config.py`:
- `VIDEO_TARGET_RESOLUTION` - Output resolution tuple
- `VIDEO_TARGET_BITRATE` - String like "800k" or "2M"
- `VIDEO_PRESET` - ffmpeg preset: "slow" (better compression) or "fast" (quicker)

### Changing Responsive Sizes

Edit `RESPONSIVE_SIZES` list in `config.py` to add/remove size variants.

## Important Notes

- **Automatic parsing**: Use folder naming patterns (`1920x1080_q85`) instead of editing config.py for new dimensions
- **Backward compatibility**: Legacy named sections in config.py still work
- **ffmpeg requirement**: Video processing requires system ffmpeg installation (not just the Python wrapper)
- **Directory requirements**:
  - resize.py and video_resize.py: `big/` input directory with section subfolders
  - resize_for_media_query.py: `rsz_for_medQ/` input directory
  - Output directories are created automatically
- **Pillow 10.0.0+**: Code uses `Image.Resampling.LANCZOS` (not deprecated `Image.LANCZOS`)
- **Folder name parsing**: Implemented in `utils.py` with full test coverage in `test_utils.py`

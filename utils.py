"""
Utility functions for image and video processing.
"""

import re
from config import SECTION_SIZES, SECTION_QUALITIES, DEFAULT_SIZE, DEFAULT_QUALITY


def parse_folder_name(folder_name):
    """
    Parse folder name to extract dimensions and quality settings.

    Supports patterns:
    - 1920x1080          -> (1920, 1080), default quality
    - 800x600_q90        -> (800, 600), quality 90
    - 1024x_q75          -> (1024, None), quality 75 (maintains aspect ratio)
    - x768_q80           -> (None, 768), quality 80 (maintains aspect ratio)
    - products_545x545   -> (545, 545), default quality
    - products_545x545_q35 -> (545, 545), quality 35

    Falls back to named sections in config.py if pattern not found.

    Args:
        folder_name (str): The folder name to parse

    Returns:
        tuple: ((width, height), quality) where width/height can be None to maintain aspect ratio
    """
    # Check if it's a named section first (backward compatibility)
    if folder_name in SECTION_SIZES:
        size = SECTION_SIZES.get(folder_name)
        quality = SECTION_QUALITIES.get(folder_name, DEFAULT_QUALITY)
        return size, quality

    # Pattern: optional_name_WIDTHxHEIGHT_qQUALITY
    # Examples: 1920x1080_q85, products_800x600_q90, 1024x_q75
    pattern = r'(?:.*_)?(\d+|)x(\d+|)(?:_q(\d+))?'
    match = re.search(pattern, folder_name, re.IGNORECASE)

    if match:
        width_str, height_str, quality_str = match.groups()

        # Parse width (empty string means None for aspect ratio)
        width = int(width_str) if width_str else None

        # Parse height (empty string means None for aspect ratio)
        height = int(height_str) if height_str else None

        # If both are None, no valid dimension found - use default
        if width is None and height is None:
            return DEFAULT_SIZE, DEFAULT_QUALITY

        # Parse quality (default if not specified)
        quality = int(quality_str) if quality_str else DEFAULT_QUALITY

        # Validate quality range
        quality = max(0, min(100, quality))

        return (width, height), quality

    # No pattern matched - use defaults
    return DEFAULT_SIZE, DEFAULT_QUALITY


def get_section_config(folder_name):
    """
    Get the complete configuration for a section/folder.

    Args:
        folder_name (str): The folder name

    Returns:
        dict: Configuration with 'size' and 'quality' keys
    """
    size, quality = parse_folder_name(folder_name)
    return {
        'size': size,
        'quality': quality,
        'name': folder_name
    }

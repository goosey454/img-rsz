"""
Configuration settings for image and video processing.
"""

import os

# Base directories
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_DIR = os.path.join(BASE_DIR, "big")
OUTPUT_DIR = os.path.join(BASE_DIR, "small")

# Responsive image directories
RESPONSIVE_INPUT_DIR = os.path.join(BASE_DIR, "rsz_for_medQ")
RESPONSIVE_OUTPUT_DIR = os.path.join(BASE_DIR, "medQ_rszd")

# Image section sizes (width, height) - None for height maintains aspect ratio
SECTION_SIZES = {
    "latest-offers": (737, 460),
    "headers": (2903, 549),
    "products": (545, 545),
    "blog-banner": (1024, 768),
    "blog-content": (790, 593),
    "blog-thumbnail": (248, 230),
    "nav-bg": (333, 900),
    "backgrounds": (2902, 1372),
    "header-logo": (950, 601),
    "hero-fullscreen": (1920, 1280),
    "care-levels": (518, 345),
    "steve_test": (550, None),
    "sched_tour_email_banner": (700, 300),
    "original-size": None,
    "518x518": (518, 518),
    "259x146": (259, 146),
    "286x231": (286, 231),
    "590x393": (590, 393),
    "590x333": (590, 333),
    "525x800": (525, 800),
    "300x1200": (300, 1200),
    "375x1020": (375, 1020),
    "465x865": (465, 865),
    "462x1175": (462, 1175),
    "660x600": (660, 600),
    "518x388": (518, 388),
    "500x500": (500, 500),
    "520x390": (520, 390),
}

# Image quality settings per section (0-100)
SECTION_QUALITIES = {
    "blog-thumbnail": 100,
    "blog-content": 70,
    "blog-banner": 75,
    "headers": 65,
    "products": 35,
    "backgrounds": 75,
    "nav-bg": 100,
    "header-logo": 40,
    "hero-fullscreen": 75,
    "care-levels": 80,
    "steve_test": 65,
    "sched_tour_email_banner": 100,
    "original-size": 90,
    "518x518": 90,
    "259x146": 100,
    "286x231": 100,
    "590x393": 100,
    "590x333": 90,
    "525x800": 90,
    "300x1200": 90,
    "375x1020": 90,
    "465x865": 90,
    "462x1175": 50,
    "660x600": 70,
    "518x388": 95,
    "500x500": 100,
    "520x390": 100,
}

# Default settings for unknown sections
DEFAULT_SIZE = (1920, 1080)
DEFAULT_QUALITY = 35

# Video settings
VIDEO_TARGET_RESOLUTION = (1280, 720)  # 720p
VIDEO_TARGET_BITRATE = "800k"
VIDEO_PRESET = "slow"  # slow = better compression, fast = quicker encoding

# Responsive image target sizes (width, height)
RESPONSIVE_SIZES = [
    (300, 1280),
    (375, 1020),
    (465, 865),
]

# Supported file extensions
IMAGE_EXTENSIONS = ('.png', '.jpg', '.jpeg', '.gif', '.webp', '.bmp')
VIDEO_EXTENSIONS = ('.mp4', '.mov', '.avi', '.mkv', '.webm')

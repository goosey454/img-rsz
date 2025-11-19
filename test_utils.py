"""
Tests for utility functions.
Run with: python test_utils.py
"""

from utils import parse_folder_name


def test_parse_folder_name():
    """Test various folder naming patterns."""

    test_cases = [
        # (folder_name, expected_size, expected_quality)
        ("1920x1080", (1920, 1080), 35),  # Default quality
        ("800x600_q90", (800, 600), 90),
        ("1024x_q75", (1024, None), 75),  # Maintains aspect ratio by width
        ("x768_q80", (None, 768), 80),    # Maintains aspect ratio by height
        ("products_545x545", (545, 545), 35),
        ("thumbnails_300x300_q95", (300, 300), 95),
        ("hero-images_1920x1080_q85", (1920, 1080), 85),
        ("2560x1440_q70", (2560, 1440), 70),
        ("500x", (500, None), 35),  # Width only, default quality
        ("x500", (None, 500), 35),  # Height only, default quality

        # Legacy named sections (these should come from config.py)
        ("headers", (2903, 549), 65),
        ("products", (545, 545), 35),
        ("blog-thumbnail", (248, 230), 100),

        # Edge cases
        ("random-folder", (1920, 1080), 35),  # No pattern, uses default
        ("0x0", (0, 0), 35),  # Edge case: zero dimensions
    ]

    print("Testing folder name parsing...\n")

    passed = 0
    failed = 0

    for folder, expected_size, expected_quality in test_cases:
        size, quality = parse_folder_name(folder)

        if size == expected_size and quality == expected_quality:
            print(f"✓ '{folder}' -> size={size}, quality={quality}")
            passed += 1
        else:
            print(f"✗ '{folder}' -> Expected size={expected_size}, quality={expected_quality}, "
                  f"but got size={size}, quality={quality}")
            failed += 1

    print(f"\n{'='*60}")
    print(f"Results: {passed} passed, {failed} failed")
    print(f"{'='*60}")

    return failed == 0


if __name__ == "__main__":
    success = test_parse_folder_name()
    exit(0 if success else 1)

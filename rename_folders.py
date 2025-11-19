"""
One-time script to rename existing folders to include quality settings.
This will convert folders like "259x146" to "259x146_q100".
"""

import os
from config import INPUT_DIR, SECTION_SIZES, SECTION_QUALITIES


def get_new_folder_name(old_name):
    """
    Generate new folder name with quality setting.

    Args:
        old_name (str): Current folder name

    Returns:
        str: New folder name with quality, or None if no change needed
    """
    # Get the size and quality from config
    size = SECTION_SIZES.get(old_name)
    quality = SECTION_QUALITIES.get(old_name)

    if quality is None:
        return None  # Not a configured section

    # Check if quality is already in the name
    if f"_q{quality}" in old_name.lower():
        return None  # Already has quality

    # Build new name based on size
    if size is None:
        # original-size case - no dimensions to add
        return f"{old_name}_q{quality}"
    elif size[1] is None:
        # Width only (maintains aspect ratio)
        return f"{old_name}_{size[0]}x_q{quality}"
    else:
        # Both dimensions
        # Check if name already has dimensions
        if old_name in [f"{size[0]}x{size[1]}", f"{size[1]}x{size[0]}"]:
            # Simple dimension name, just add quality
            return f"{old_name}_q{quality}"
        else:
            # Named section, add dimensions and quality
            return f"{old_name}_{size[0]}x{size[1]}_q{quality}"


def main():
    """Rename all folders in INPUT_DIR to include quality settings."""

    if not os.path.exists(INPUT_DIR):
        print(f"Input directory '{INPUT_DIR}' does not exist.")
        return

    print(f"Scanning folders in: {INPUT_DIR}\n")

    folders = [f for f in os.listdir(INPUT_DIR) if os.path.isdir(os.path.join(INPUT_DIR, f))]

    if not folders:
        print("No folders found to rename.")
        return

    renames = []

    for folder in sorted(folders):
        new_name = get_new_folder_name(folder)
        if new_name:
            renames.append((folder, new_name))

    if not renames:
        print("No folders need renaming (all already have quality settings or aren't configured).")
        return

    print("The following folders will be renamed:\n")
    for old, new in renames:
        print(f"  {old:<30} -> {new}")

    print(f"\nTotal: {len(renames)} folder(s) to rename")
    print("\nRenaming folders...\n")

    for old_name, new_name in renames:
        old_path = os.path.join(INPUT_DIR, old_name)
        new_path = os.path.join(INPUT_DIR, new_name)

        try:
            os.rename(old_path, new_path)
            print(f"✓ Renamed: {old_name} -> {new_name}")
        except Exception as e:
            print(f"✗ Failed to rename {old_name}: {e}")

    print("\nRenaming complete!")


if __name__ == "__main__":
    main()

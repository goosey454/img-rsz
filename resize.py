from PIL import Image, ImageOps
import os
import logging
import shutil
from config import INPUT_DIR, OUTPUT_DIR, IMAGE_EXTENSIONS
from utils import parse_folder_name

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def clear_directory(directory):
    for root, dirs, files in os.walk(directory, topdown=False):
        for name in files:
            os.remove(os.path.join(root, name))
        for name in dirs:
            shutil.rmtree(os.path.join(root, name))

def resize_and_crop(image, size):
    """
    Resizes an image to (width, height).
    If height is None, we only resize by width 
    while maintaining aspect ratio (no cropping).
    """

    # If size is a 2-tuple but second item is None => only constrain width
    if size[1] is None:
        aspect_ratio = image.width / image.height
        new_width = size[0]
        new_height = int(new_width / aspect_ratio)
        return image.resize((new_width, new_height), Image.Resampling.LANCZOS)

    # Otherwise, do the normal "resize and crop" approach
    aspect_ratio = image.width / image.height
    new_width = size[0]
    new_height = round(new_width / aspect_ratio)

    # If the computed new_height is smaller than the target,
    # resize by height instead.
    if new_height < size[1]:
        new_height = size[1]
        new_width = round(new_height * aspect_ratio)

    image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)

    # Crop the image to the exact desired size
    top = (new_height - size[1]) / 2
    bottom = (new_height + size[1]) / 2
    left = (new_width - size[0]) / 2
    right = (new_width + size[0]) / 2

    return image.crop((left, top, right, bottom))

def process_image(file_path):
    logging.info(f"Processing image: {file_path}")
    image = Image.open(file_path)

    # Fix orientation based on EXIF
    image = ImageOps.exif_transpose(image)

    # Check if the image has transparency.
    # For images in 'RGBA' or 'LA' mode, or 'P' mode images with transparency info, preserve the alpha channel.
    has_transparency = image.mode in ("RGBA", "LA") or (image.mode == "P" and "transparency" in image.info)
    if has_transparency:
        image = image.convert("RGBA")
    else:
        image = image.convert("RGB")

    # Determine folder (section) and parse dimensions/quality from folder name
    section = os.path.basename(os.path.dirname(file_path))
    size, quality = parse_folder_name(section)

    logging.info(f"Processing '{section}' - Size: {size}, Quality: {quality}")

    # Only resize if we actually have a size tuple (not None)
    if size is not None:
        image = resize_and_crop(image, size)
    else:
        logging.info(f"Optimizing without resizing for section: {section}")

    # Maintain folder structure
    output_subdir = os.path.join(OUTPUT_DIR, section)
    os.makedirs(output_subdir, exist_ok=True)
    file_name = os.path.splitext(os.path.basename(file_path))[0]

    # Save WebP version
    output_webp_path = os.path.join(output_subdir, f"{file_name}.webp")
    image.save(output_webp_path, 'WEBP', quality=quality, optimize=True)
    
    # Save PNG version (preserves transparency)
    output_png_path = os.path.join(output_subdir, f"{file_name}.png")
    # PNG compression level (0-9, where 9 is maximum compression)
    # PNG is lossless, so compression level only affects file size, not quality
    # Using level 9 for maximum compression to minimize file size
    image.save(output_png_path, 'PNG', compress_level=9, optimize=True)
    
    # Save JPG version
    # Convert to RGB if image has transparency (JPG doesn't support alpha channels)
    jpg_image = image
    if has_transparency:
        # Create a white background
        background = Image.new('RGB', image.size, (255, 255, 255))
        # Paste the image on the background using alpha as mask
        background.paste(image, mask=image.split()[3] if image.split()[3] else None)
        jpg_image = background
    
    output_jpg_path = os.path.join(output_subdir, f"{file_name}.jpg")
    jpg_image.save(output_jpg_path, 'JPEG', quality=quality, optimize=True)

    logging.info(f"Image processed and saved as WebP to {output_webp_path}")
    logging.info(f"Image processed and saved as PNG to {output_png_path}")
    logging.info(f"Image processed and saved as JPG to {output_jpg_path}")

def main():
    logging.info("Starting image processing...")
    clear_directory(OUTPUT_DIR)

    total_images = sum([len(files) for _, _, files in os.walk(INPUT_DIR)])
    logging.info(f"Total images to process: {total_images}")

    for root, _, files in os.walk(INPUT_DIR):
        for file in files:
            if file.lower().endswith(IMAGE_EXTENSIONS):
                process_image(os.path.join(root, file))

    logging.info("Image processing completed.")

if __name__ == "__main__":
    main()

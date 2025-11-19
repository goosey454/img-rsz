from PIL import Image
import os
import shutil
from config import RESPONSIVE_INPUT_DIR, RESPONSIVE_OUTPUT_DIR, RESPONSIVE_SIZES, IMAGE_EXTENSIONS

def resize_for_media_query(image_path, output_dir, sizes):
    """
    Resizes the given image to multiple sizes and converts it to .webp format.

    Parameters:
        image_path (str): Path to the input image file.
        output_dir (str): Directory to save the resized images.
        sizes (list of tuple): List of (width, height) tuples for resizing.
                               If one dimension is None, the missing dimension is
                               computed based on the image's aspect ratio.
    Returns:
        None
    """
    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)

    try:
        # Open the image
        with Image.open(image_path) as img:
            # Convert to RGBA to ensure transparency is handled
            img = img.convert("RGBA")

            # Loop through each target size tuple
            for width, height in sizes:
                base_name = os.path.splitext(os.path.basename(image_path))[0]

                # Check if both dimensions are None (skip if so)
                if width is None and height is None:
                    print(f"Skipping size (None, None) for image: {image_path}")
                    continue

                # Case 1: Only height is None - compute height based on width.
                if height is None and width is not None:
                    new_width = width
                    new_height = int(new_width * img.height / img.width)
                    resized_img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
                    output_file = os.path.join(output_dir, f"{base_name}_{new_width}x{new_height}.webp")
                    try:
                        resized_img.save(output_file, "webp")
                        print(f"Saved resized image: {output_file}")
                    except Exception as save_error:
                        print(f"Error saving file {output_file}: {save_error}")
                    continue

                # Case 2: Only width is None - compute width based on height.
                if width is None and height is not None:
                    new_height = height
                    new_width = int(new_height * img.width / img.height)
                    resized_img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
                    output_file = os.path.join(output_dir, f"{base_name}_{new_width}x{new_height}.webp")
                    try:
                        resized_img.save(output_file, "webp")
                        print(f"Saved resized image: {output_file}")
                    except Exception as save_error:
                        print(f"Error saving file {output_file}: {save_error}")
                    continue

                # Case 3: Both dimensions are provided.
                # Create a new image with the target size and a transparent background.
                resized_canvas = Image.new("RGBA", (width, height), (255, 255, 255, 0))

                # Calculate the scaling factor to fit the image within the target dimensions.
                img_ratio = img.width / img.height
                target_ratio = width / height

                if img_ratio > target_ratio:
                    # Image is wider than the target aspect ratio.
                    new_width = width
                    new_height = int(width / img_ratio)
                else:
                    # Image is taller than the target aspect ratio.
                    new_width = int(height * img_ratio)
                    new_height = height

                # Resize the image while maintaining aspect ratio.
                resized_img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)

                # Center the resized image on the canvas.
                x_offset = (width - new_width) // 2
                y_offset = (height - new_height) // 2
                resized_canvas.paste(resized_img, (x_offset, y_offset))

                output_file = os.path.join(output_dir, f"{base_name}_{width}x{height}.webp")
                try:
                    resized_canvas.save(output_file, "webp")
                    print(f"Saved resized image: {output_file}")
                except Exception as save_error:
                    print(f"Error saving file {output_file}: {save_error}")

    except Exception as e:
        print(f"Error processing image {image_path}: {e}")

if __name__ == "__main__":
    # Clear the output directory if it exists.
    if os.path.exists(RESPONSIVE_OUTPUT_DIR):
        shutil.rmtree(RESPONSIVE_OUTPUT_DIR)
    os.makedirs(RESPONSIVE_OUTPUT_DIR, exist_ok=True)

    # Ensure input directory exists.
    if not os.path.exists(RESPONSIVE_INPUT_DIR):
        print(f"Input directory '{RESPONSIVE_INPUT_DIR}' does not exist. Please create it and add images.")
        exit(1)

    # Process each image in the input directory.
    for filename in os.listdir(RESPONSIVE_INPUT_DIR):
        input_image_path = os.path.join(RESPONSIVE_INPUT_DIR, filename)

        # Skip non-image files.
        if not filename.lower().endswith(IMAGE_EXTENSIONS):
            print(f"Skipping non-image file: {filename}")
            continue

        print(f"Processing image: {input_image_path}")
        resize_for_media_query(input_image_path, RESPONSIVE_OUTPUT_DIR, RESPONSIVE_SIZES)

    print("Processing complete. Resized images are saved in the output directory.")

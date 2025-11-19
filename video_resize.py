import ffmpeg
import os
import logging
from config import (
    INPUT_DIR,
    OUTPUT_DIR,
    VIDEO_TARGET_RESOLUTION,
    VIDEO_TARGET_BITRATE,
    VIDEO_PRESET,
    VIDEO_EXTENSIONS
)

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def process_video(file_path):
    """Resize and compress a video to both MP4 and WebM formats using FFmpeg."""
    logging.info(f"Processing video: {file_path}")
    
    # Derive file name and output file paths
    file_name = os.path.splitext(os.path.basename(file_path))[0]
    mp4_output = os.path.join(OUTPUT_DIR, f"{file_name}.mp4")
    webm_output = os.path.join(OUTPUT_DIR, f"{file_name}.webm")
    
    try:
        # Create an FFmpeg stream that reads the input file and applies scaling
        stream = ffmpeg.input(file_path).filter('scale', VIDEO_TARGET_RESOLUTION[0], VIDEO_TARGET_RESOLUTION[1])
        
        # Chain two output commands to generate both MP4 and WebM files in one go.
        # MP4 output: uses libx264 and AAC for wide compatibility.
        # WebM output: uses libvpx-vp9 for video and libvorbis for audio.
        (
            stream
            .output(mp4_output,
                    vcodec='libx264',
                    acodec='aac',
                    video_bitrate=VIDEO_TARGET_BITRATE,
                    preset=VIDEO_PRESET,         # Balances encoding speed vs. compression efficiency
                    movflags='+faststart')   # Optimizes file for web streaming
            .output(webm_output,
                    vcodec='libvpx-vp9',
                    acodec='libvorbis',
                    video_bitrate=VIDEO_TARGET_BITRATE)
            .overwrite_output()  # Overwrite existing files if needed
            .run(capture_stdout=True, capture_stderr=True)
        )
        
        logging.info(f"Video processed and saved as:\n  MP4: {mp4_output}\n  WebM: {webm_output}")
    except ffmpeg.Error as e:
        logging.error(f"Error processing {file_path}: {e.stderr.decode()}")

def main():
    # Ensure the output directory exists
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Count the total number of videos to process
    total_videos = sum([
        len(files) for _, _, files in os.walk(INPUT_DIR)
        if any(file.lower().endswith(VIDEO_EXTENSIONS) for file in files)
    ])
    logging.info(f"Total videos to process: {total_videos}")

    # Walk through the input directory and process each video file found
    for root, _, files in os.walk(INPUT_DIR):
        for file in files:
            if file.lower().endswith(VIDEO_EXTENSIONS):
                process_video(os.path.join(root, file))

if __name__ == "__main__":
    main()
    
# The script above defines a function process_video(file_path) that takes a video file path as input, resizes the video to the specified resolution, and compresses it to both MP4 and WebM formats using FFmpeg. The main() function walks through the input directory, identifies video files, and processes each one accordingly.
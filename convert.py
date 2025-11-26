import cv2
import numpy as np
import json
import os


# --- Helper function for color hex conversion ---
def color_to_hex(bgr_tuple):
    """
    Converts a single BGR color tuple (e.g., [255, 87, 51]) to a 6-character
    hexadecimal string (e.g., 'FF5733').
    OpenCV uses BGR, but hex codes are conventionally RRGGBB.
    """
    # Unpack the BGR values
    b, g, r = bgr_tuple

    # Format the R, G, B components into a single hex string
    # The format specifier {:02X} converts the number to 2-digit uppercase hex.
    return f"#{r:02X}{g:02X}{b:02X}"


# ----------------------------------------------------------------------


def video_to_downscaled_color_array(
    video_path, output_width=39, output_height=42, fps_to_capture=15
):
    """
    Converts a video into a list of downscaled frames, where each pixel
    is represented by a full color hex code string.
    """
    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print(f"Error: Could not open video file at {video_path}")
        return None

    original_fps = cap.get(cv2.CAP_PROP_FPS)

    if original_fps > 0:
        frame_interval = int(round(original_fps / fps_to_capture))
    else:
        print("Warning: Original FPS not found. Assuming 30 FPS for calculation.")
        frame_interval = int(round(30 / fps_to_capture))

    if frame_interval < 1:
        frame_interval = 1

    print(f"Original FPS: {original_fps:.2f}")
    print(f"Target FPS: {fps_to_capture}")
    print(f"Reading every {frame_interval} frame(s) to achieve target FPS.")

    frames_of_hex_strings = []
    frame_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if frame_count % frame_interval == 0:
            # 1. Downscale the frame directly (retains 3 color channels)
            # The shape will be (output_height, output_width, 3).
            downscaled_frame = cv2.resize(
                frame,
                (output_width, output_height),
                interpolation=cv2.INTER_AREA,  # cv2.INTER_AREA still correctly averages all 3 channels
            )

            # 2. Convert the NumPy array of BGR values to a list of hex strings
            hex_frame = []

            # Iterate through rows
            for row in downscaled_frame:
                hex_row = []

                # Iterate through columns (pixels)
                for pixel_bgr in row:
                    # Convert the BGR array (e.g., [100, 200, 50]) to a hex string
                    hex_code = color_to_hex(pixel_bgr)
                    hex_row.append(hex_code)

                hex_frame.append(hex_row)

            # 3. Store the list of lists of hex strings
            frames_of_hex_strings.append(hex_frame)

        frame_count += 1

    cap.release()
    cv2.destroyAllWindows()

    print(f"\n--- Processing Complete ---")
    print(f"Total original frames processed: {frame_count}")
    print(f"Total frames captured: {len(frames_of_hex_strings)}")

    return frames_of_hex_strings


# ----------------------------------------------------------------------
## 💾 Save data to JSON
# ----------------------------------------------------------------------


def save_frames_to_json(frames_list, output_json_path):
    """
    Saves a list of downscaled frame arrays (containing hex strings)
    into a JSON file.
    """
    print(f"\n--- Preparing JSON Output ---")

    json_data = {}

    for i, frame_data_list in enumerate(frames_list):
        json_data[str(i)] = frame_data_list

    try:
        with open(output_json_path, "w") as f:
            json.dump(json_data, f, indent=2)

        print(f"Successfully saved {len(frames_list)} frames to: {output_json_path}")
        if frames_list and frames_list[0]:
            print(f"Example color hex code from first frame: {frames_list[0][0][0]}")

    except Exception as e:
        print(f"Error saving JSON file: {e}")


# --- Configuration and Execution ---
if __name__ == "__main__":
    # 🚨 CONFIGURATION
    # Update this path to your actual video file.
    VIDEO_FILE = "wow.gif"
    OUTPUT_JSON_FILE = "data.json"

    TARGET_WIDTH = 39
    TARGET_HEIGHT = 42
    TARGET_FPS = 15
    # --------------------------------

    # 1. Process the video
    video_data = video_to_downscaled_color_array(
        video_path=VIDEO_FILE,
        output_width=TARGET_WIDTH,
        output_height=TARGET_HEIGHT,
        fps_to_capture=TARGET_FPS,
    )

    # 2. Save the resulting list of lists to JSON
    if video_data:
        save_frames_to_json(video_data, OUTPUT_JSON_FILE)

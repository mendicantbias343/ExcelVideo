# Visualize your GIF/MP4 in Excel

Here is what the application stack does:

- Converts a gif/mp4 video to a JSON of hex codes
- Loads that into the provided Excel and shows that mp4/gif in the sheet.

## Run your own

1. Download your choice of video/gif (supports MP4, GIF, MMPEG only - or whatever OpenCV parser supports).
2. Open covert.py and set the following vars in main:

```
VIDEO_FILE = "wow.gif" # Name of the file
OUTPUT_JSON_FILE = "data.json" # name of the output JSON file

TARGET_WIDTH = 39 # number of cells on the Excel that would be required to be filled for the width
TARGET_HEIGHT = 42 # number of cells required for height
TARGET_FPS = 15 # number of frames to be picked up per second
```

3. Run the following commands

```
# Create a virtual environment
python3 -m venv .venv

# Activate the virtual environment
# On macOS/Linux:
source .venv/bin/activate
# On Windows (PowerShell):
.venv\Scripts\Activate.ps1

# Upgrade pip
pip install --upgrade pip

# Install required packages
pip install opencv-python numpy
```

4. Open the Excel file and press `Alt + F11` to open the VBA panels.
5. Open the code and update the following at the top of the code

```
' ---------------------------------------------------------
' CONFIGURATION
' ---------------------------------------------------------
' Update this path to point to your JSON file
Private Const JSON_FILE_PATH As String = "D:\Code\Projects\ExcelVideo\conversion\data.json"
' Absolute path to the file. You can run `PWD` on the cmd to identify the path

' How many cells wide is your image?
' (The same as TARGET_WIDTH that you have in your Python file )
Private Const GRID_WIDTH As Integer = 39

' Target Frames Per Second - same as the FPS you picked up
Private Const FPS As Integer = 15
```

6. Press the play button and select the RunAnimation function
   below:
   ![alt text](image.png)

7. If no errors, your excel should now start showing the gif. To stop, press the stop button (on the above screen)
8.

# Results

It works.

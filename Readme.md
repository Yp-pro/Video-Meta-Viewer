# Video Meta Viewer

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![PySide6](https://img.shields.io/badge/PySide6-267292?style=for-the-badge&logo=qt&logoColor=white)

A simple, modern desktop application for viewing the metadata of video files. Just drag and drop a video, and a `.txt` file with all the stream and format information will be created next to it.

### The Problem It Solves

Accessing detailed video metadata like codecs, bitrates, and container formats often requires complex command-line tools. This app provides a user-friendly graphical interface for `ffprobe` (part of the powerful ffmpeg suite), making metadata extraction instant and effortless.

### Features
- **Drag & Drop Interface:** No need to browse for files.
- **Non-Blocking UI:** The analysis runs in a separate thread, so the app never freezes.
- **Detailed JSON Output:** Exports all available metadata into a clean, human-readable `.txt` file.
- **Cross-Platform:** Built with Python and PySide6.
- **External Tool Integration:** Demonstrates robust interaction with the powerful `ffprobe` command-line tool.

### Prerequisites: `ffmpeg`

This application uses `ffprobe` to read video data. You **must** have `ffmpeg` installed on your system and available in your system's PATH.

- **Windows:** Download from [gyan.dev](https://www.gyan.dev/ffmpeg/builds/) (get the "full" build) and follow a guide to add it to your PATH.
- **macOS:** Use Homebrew: `brew install ffmpeg`
- **Linux (Debian/Ubuntu):** `sudo apt update && sudo apt install ffmpeg`

### Installation & Usage

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/Yp-pro/Video-Meta-Viewer.git
    cd Video-Meta-Viewer
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the application:**
    ```bash
    python meta_viewer.py
    ```
4.  **Drag and drop a video file onto the window.** A `.txt` file with the metadata will appear in the same folder as the video.
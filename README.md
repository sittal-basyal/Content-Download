# Python Video Downloader

A Python-based video downloader powered by [`yt-dlp`](https://github.com/yt-dlp/yt-dlp) that downloads videos from supported platforms such as YouTube, Facebook, and Instagram.

The downloader selects the best available video and audio formats, merges them into a single file using FFmpeg, and saves the result locally.

## Features

- **Multi-platform support:** Download videos from platforms supported by `yt-dlp`.
- **Best available quality:** Selects the best available video and audio streams.
- **Automatic merging:** Uses FFmpeg to combine separate video and audio streams.
- **MP4 output:** Merges downloaded streams into an MP4 container when applicable.
- **Progress updates:** Displays download progress and speed.
- **Retry mechanism:** Retries failed downloads.
- **Custom output directory:** Saves videos to a specified folder.
- **Windows compatibility:** Supports Windows-friendly filenames.

## Tech Stack

- Python
- yt-dlp
- FFmpeg
- PowerShell

## Project Structure

```text
Content/
├── .venv/
├── content.py
└── README.md
```

Downloaded videos are saved in:

```text
C:\SHITTAL\Content
```

## Requirements

- Python 3.10 or newer
- FFmpeg and FFprobe
- Internet connection
- Access to the video you want to download

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd Content
```

Alternatively, download the project files directly.

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

Activate it in PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution for the current session, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then activate the environment again.

### 3. Install Python dependencies

```powershell
python -m pip install -U yt-dlp
```

### 4. Install FFmpeg

On Windows, you can install FFmpeg using WinGet:

```powershell
winget install Gyan.FFmpeg
```

Restart your terminal after installation.

Verify the installation:

```powershell
ffmpeg -version
ffprobe -version
```

If FFmpeg is not recognized, configure its installation directory in the system PATH or specify its location in the Python configuration.

## Usage

Run the downloader:

```powershell
python content.py
```

Paste the URL of the video when prompted:

```text
Paste video URL: https://www.facebook.com/reel/VIDEO_ID
```

The downloader will:

1. Extract available video information.
2. Select the best available video and audio formats.
3. Download the streams.
4. Merge them using FFmpeg when necessary.
5. Save the final video to the output directory.

## Output

Downloaded videos are saved in:

```text
C:\SHITTAL\Content
```

Example filename:

```text
4540884409573078_Video_Title.mp4
```

The final filename depends on the source video's ID and title.

## Troubleshooting

### `ModuleNotFoundError: No module named 'yt_dlp'`

Make sure your virtual environment is activated and install the dependency:

```powershell
python -m pip install -U yt-dlp
```

### FFmpeg is not installed

Verify that FFmpeg is accessible:

```powershell
ffmpeg -version
```

If it is installed but not recognized, restart the terminal or configure its location in the downloader.

### Invalid filename errors

Long titles or unsupported filename characters may cause errors on Windows. Use a shortened title and enable Windows-compatible filenames in the `yt-dlp` options.

### Video download fails

- Check your internet connection.
- Update `yt-dlp` to the latest version.
- Verify that the video URL is correct.
- Check whether the content requires authentication or is restricted.
- Confirm that FFmpeg is available if separate streams need merging.

## Responsible Use

Use this project only for videos you own or are authorized to download. Respect copyright, platform terms of service, privacy, and applicable laws. This project does not bypass DRM or private-content access controls.

## Future Improvements

- Build a Streamlit graphical user interface.
- Add video quality selection.
- Support choosing the download directory.
- Display a visual progress bar.
- Add download history and error logging.
- Allow users to choose between video and audio downloads.


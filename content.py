
from pathlib import Path
import yt_dlp

DOWNLOAD_DIR = Path(r"C:\Users\SHITTAL\Content\Videos")
DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)


def download_video(url: str):
    
    options = {
        "format": "bv*+ba/b",
        "outtmpl": str(DOWNLOAD_DIR / "%(id)s_%(title).80s.%(ext)s"),
        "merge_output_format": "mp4",
        "ffmpeg_location": r"C:\Users\SHITTAL\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build\bin",
        "windowsfilenames": True,
        "trim_file_name": 150,
        "noplaylist": True,
        "progress_hooks": [show_progress],
        "retries": 3,
    }

    try:
        with yt_dlp.YoutubeDL(options) as downloader:
            downloader.download([url])

        print("\nDownload finished!")

    except Exception as error:
        print(f"\nDownload failed: {error}")


def show_progress(data):
    if data["status"] == "downloading":
        percent = data.get("_percent_str", "").strip()
        speed = data.get("_speed_str", "").strip()
        print(f"\rDownloading: {percent} | Speed: {speed}", end="")

    elif data["status"] == "finished":
        print("\nDownload complete. Processing file...")


if __name__ == "__main__":
    video_url = input("Paste video URL: ").strip()

    if video_url:
        download_video(video_url)
    else:
        print("Please enter a valid URL.")

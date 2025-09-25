import yt_dlp
import os
import sys

def download_media():
    url = input("Enter video URL: ").strip()
    if not url:
        print("No URL provided. Exiting…")
        sys.exit(0)

    # First, fetch video information
    try:
        ydl_opts = {"quiet": True, "skip_download": True}
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
    except Exception as e:
        print(f"Failed to retrieve info: {e}")
        sys.exit(1)

    title = info.get("title", "Video")
    print(f"\nTitle: {title}")

    # Extract all available resolutions (including video-only and muxed)
    video_formats = [
        f for f in info.get("formats", [])
        if f.get("vcodec") != "none" and f.get("height")
    ]
    resolutions = sorted({f.get("height") for f in video_formats}, reverse=True)
    res_text = ", ".join(f"{r}p" for r in resolutions) if resolutions else "none"

    # Menu
    print("\nWhat would you like to download?")
    print("1) Best quality video")
    print(f"2) Choose specific resolution (available: {res_text})")
    print("3) Audio only (mp3)")

    choice = input("Choice (1/2/3): ").strip()
    download_path = os.path.expanduser("~/Downloads")

    if choice == "1":
        print("Downloading best quality video…")
        ydl_opts = {
            "outtmpl": f"{download_path}/%(title)s.%(ext)s",
            "format": "bestvideo+bestaudio/best",
            "merge_output_format": "mp4",
        }

    elif choice == "2":
        if not resolutions:
            print("No suitable video formats found.")
            return
        print("\nAvailable resolutions:")
        for i, r in enumerate(resolutions, start=1):
            print(f"{i}) {r}p")
        sel = input("Which quality do you want?: ").strip()
        try:
            idx = int(sel) - 1
            height = resolutions[idx]
            print(f"Downloading {height}p…")
            ydl_opts = {
                "outtmpl": f"{download_path}/%(title)s.%(ext)s",
                "format": f"bestvideo[height={height}]+bestaudio/best",
                "merge_output_format": "mp4",
            }
        except Exception:
            print("Invalid selection.")
            return

    elif choice == "3":
        print("Downloading audio…")
        ydl_opts = {
            "outtmpl": f"{download_path}/%(title)s.%(ext)s",
            "format": "bestaudio/best",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
        }

    else:
        print("Invalid choice.")
        return

    # Start download
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("\nDownload completed ✅")
    except Exception as e:
        print(f"Error: {e}")

# ----------------
if __name__ == "__main__":
    download_media()

import yt_dlp
import os
import sys

def download_media():
    url = input("Video URL'sini girin: ").strip()
    if not url:
        print("URL girmediniz, çıkılıyor…")
        sys.exit(0)

    # First, fetch video information
    try:
        ydl_opts = {"quiet": True, "skip_download": True}
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
    except Exception as e:
        print(f"Bilgi alınamadı: {e}")
        sys.exit(1)

    title = info.get("title", "Video")
    print(f"\nBaşlık: {title}")

    # Extract all available resolutions (including video-only and muxed)
    video_formats = [
        f for f in info.get("formats", [])
        if f.get("vcodec") != "none" and f.get("height")
    ]
    resolutions = sorted({f.get("height") for f in video_formats}, reverse=True)
    res_text = ", ".join(f"{r}p" for r in resolutions) if resolutions else "yok"

    # Menu
    print("\nNe indirmek istersiniz?")
    print("1) En iyi kalite video")
    print(f"2) Belirli çözünürlük seç (mevcut: {res_text})")
    print("3) Sadece ses (mp3)")

    choice = input("Seçim (1/2/3): ").strip()
    download_path = os.path.expanduser("~/Downloads")

    if choice == "1":
        print("En iyi kalite video indiriliyor…")
        ydl_opts = {
            "outtmpl": f"{download_path}/%(title)s.%(ext)s",
            "format": "bestvideo+bestaudio/best",
            "merge_output_format": "mp4",
        }

    elif choice == "2":
        if not resolutions:
            print("Uygun video formatı bulunamadı.")
            return
        print("\nMevcut çözünürlükler:")
        for i, r in enumerate(resolutions, start=1):
            print(f"{i}) {r}p")
        sel = input("Hangi kaliteyi istiyorsunuz?: ").strip()
        try:
            idx = int(sel) - 1
            height = resolutions[idx]
            print(f"{height}p indiriliyor…")
            ydl_opts = {
                "outtmpl": f"{download_path}/%(title)s.%(ext)s",
                "format": f"bestvideo[height={height}]+bestaudio/best",
                "merge_output_format": "mp4",
            }
        except Exception:
            print("Geçersiz seçim.")
            return

    elif choice == "3":
        print("Ses indiriliyor…")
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
        print("Geçersiz seçim.")
        return

    # Start download
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("\nİndirme tamamlandı ✅")
    except Exception as e:
        print(f"Hata: {e}")

# ----------------
if __name__ == "__main__":
    download_media()

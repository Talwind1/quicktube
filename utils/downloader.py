import yt_dlp
import os


def download_audio(youtube_url):
    os.makedirs("downloads", exist_ok=True)
    try:
        ydl_opts = {
            'format': 'bestaudio',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
            }],
            'outtmpl': 'downloads/%(title)s.%(ext)s',
            'quiet': False,
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(youtube_url, download=True)
            filename = ydl.prepare_filename(info)
            audio_file = filename.rsplit('.', 1)[0] + '.mp3'
        
        print(f"Audio downloaded: {audio_file}")
    except Exception as e:
        print(f"Download failed {e}")
        raise
    return audio_file
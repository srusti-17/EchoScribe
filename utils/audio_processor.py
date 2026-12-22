import yt_dlp
from pydub import AudioSegment
import os
from pathlib import Path
import shutil

DOWNLOAD_DIR = 'downloades'
os.makedirs(DOWNLOAD_DIR,exist_ok = True)


def ensure_ffmpeg() -> None:
    """Fail early with a useful message when audio conversion is unavailable."""
    ffmpeg = AudioSegment.converter
    if not shutil.which(ffmpeg) and not os.path.isfile(ffmpeg):
        raise RuntimeError(
            "FFmpeg is required for audio conversion but was not found. "
            "Install FFmpeg and add its bin directory to PATH."
        )


def download_youtube_audio(url: str) -> str:
    ensure_ffmpeg()
    output_path = os.path.join(DOWNLOAD_DIR, "%(title)s.%(ext)s")

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": output_path,
        "noplaylist": True,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "wav",
            }
        ],
        "quiet": False,
        "retries": 3,
        "fragment_retries": 3,
    }

    # Browser-cookie extraction can fail on machines where Edge's cookie store
    # is locked or encrypted. Use a supplied Netscape-format cookie file when
    # available, otherwise let yt-dlp continue without cookies.
    project_root = Path(__file__).resolve().parent.parent
    cookies_path = Path(
        os.getenv("YTDLP_COOKIES_FILE", project_root / "cookies.txt")
    ).expanduser()
    if cookies_path.is_file():
        ydl_opts["cookiefile"] = str(cookies_path)

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            filename = os.path.splitext(filename)[0] + ".wav"

        if not os.path.exists(filename):
            raise FileNotFoundError(
                f"Downloaded WAV file not found: {filename}"
            )

        return filename

    except Exception as e:
        if "Sign in to confirm you’re not a bot" in str(e) or "Sign in to confirm you're not a bot" in str(e):
            raise RuntimeError(
                "YouTube requires authenticated cookies for this video. Export "
                "YouTube cookies in Netscape cookies.txt format from a browser "
                "where you are signed in, then save the file as "
                f"{project_root / 'cookies.txt'}, or set YTDLP_COOKIES_FILE to "
                "its full path. Do not use cookiesfrombrowser: Edge's encrypted "
                "cookie database is not accessible on this machine."
            ) from e
        raise RuntimeError(f"YouTube audio download failed: {e}")



def convert_to_wav(input_path: str) -> str:
    """Convert any audio/video file to WAV format using pydub."""
    ensure_ffmpeg()
    output_path = os.path.splitext(input_path)[0] + "_converted.wav"
    audio = AudioSegment.from_file(input_path)
    audio = audio.set_channels(1).set_frame_rate(16000) #16khz
    audio.export(output_path, format="wav")
    return output_path



def chunk_audio(wav_path : str , chunk_minutes : int = 10) -> list:
    audio = AudioSegment.from_wav(wav_path)
    chunk_ms = chunk_minutes * 60 * 1000 

    chunks = []

    for i, start in enumerate(range(0,len(audio),chunk_ms)):
        chunk = audio[start : start + chunk_ms]
        chunk_path = f"{wav_path}_chunk_{i}.wav"
        chunk.export(chunk_path , format = "wav")

        chunks.append(chunk_path)
    
    return chunks

def process_input(source: str) -> list:
    if source.startswith("http://") or source.startswith("https://"):
        print("Detected YouTube URL. Downloading audio...")
        wav_path = download_youtube_audio(source)
    else:
        print("Detected local file. Converting to WAV...")
        wav_path = convert_to_wav(source)

    print("Chunking audio...")
    chunks = chunk_audio(wav_path)
    print(f"Audio ready — {len(chunks)} chunk(s) created.")
    return chunks



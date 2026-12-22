from utils.audio_processor import download_youtube_audio


if __name__ == "__main__":
    url = input("Enter YouTube URL: ")
    try:
        result = download_youtube_audio(url)
        print("Download successful:", result)
    except Exception as e:
        print("Error:", e)

from utils import download_audio, transcribe_audio, summarize_text


def process_video(url):
    print(f"\n{'='*60}")
    print(f"Processing: {url}")
    print(f"{'='*60}\n")
    
    try:
        audio_file = download_audio(url)
        transcript = transcribe_audio(audio_file)
        summary = summarize_text(transcript)
        
        return {
            'success': True,
            'transcript': transcript,
            'summary': summary,
            'audio_file': audio_file
        }
    except Exception as e:
        return {
            'success': False,
            'error': str(e)
        }


def main():
    print("🎥 QuickTube - YouTube Video Summarizer\n")
    
    while True:
        url = input("Enter YouTube URL (or 'quit'): ").strip()
        
        if url.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        
        if not url:
            continue
        
        result = process_video(url)
        
        if result['success']:
            print(f"\n{'='*60}")
            print("✅ SUMMARY")
            print(f"{'='*60}")
            print(f"\n{result['summary']}\n")
            print(f"Audio: {result['audio_file']}")
            print(f"{'='*60}\n")
        else:
            print(f"\n❌ Error: {result['error']}\n")


if __name__ == "__main__":
    main()
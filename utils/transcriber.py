from transformers import pipeline


transcriber = None


def load_transcriber():
    global transcriber
    if transcriber is None:
        print("Loading Whisper model...")
        transcriber = pipeline(
            "automatic-speech-recognition",
            model="openai/whisper-base"
        )
    return transcriber


def transcribe_audio(audio_file):
    try:
        model = load_transcriber()
        print("Transcribing audio...")
        
        result = model(audio_file)
        text = result["text"]
        
        print(f"Transcription complete ({len(text)} characters)")
        return text
    except Exception as e:
        print(f"Transcription failed: {e}")
        raise
from transformers import pipeline


summarizer = None


def load_summarizer():
    global summarizer
    if summarizer is None:
        print("Loading BART model...")
        summarizer = pipeline(
            "summarization",
            model="facebook/bart-large-cnn"
        )
    return summarizer


def summarize_text(text):
    try:
        model = load_summarizer()
        print("Generating summary...")
        
        words = text.split()
        if len(words) > 1000:
            text = " ".join(words[:1000])
            print("⚠️ Text truncated to 1000 words")
        
        summary = model(
            text,
            max_length=150,
            min_length=50,
            do_sample=False
        )
        
        summary_text = summary[0]['summary_text']
        print(f"Summary generated")
        
        return summary_text
    except Exception as e:
        print(f"Summarization failed: {e}")
        raise
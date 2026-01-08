import whisper

def transcribe(audio_path):
    model = whisper.load_model("base")
    result = model.transcribe(
        audio_path,
        word_timestamps=True,
        verbose=False
    )
    return result

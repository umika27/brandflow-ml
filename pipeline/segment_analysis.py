import numpy as np

def analyze_segments(transcription):
    analyzed = []

    for seg in transcription["segments"]:
        duration = seg["end"] - seg["start"]
        pause_before = seg["start"] - transcription["segments"][0]["start"]

        analyzed.append({
            "start": seg["start"],
            "end": seg["end"],
            "text": seg["text"].strip(),
            "duration": duration,
            "avg_logprob": seg.get("avg_logprob", -1),
            "pause_before": pause_before
        })

    return analyzed

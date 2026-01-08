from pipeline.extract_audio import extract_audio
from pipeline.transcribe import transcribe
from pipeline.segment_analysis import analyze_segments
from pipeline.highlight_scoring import score_segments
from pipeline.editor_agent import generate_editing_plan
from pipeline.render_video import add_captions

import json
from pipeline.feedback_learning import load_feedback, adjust_weights

feedback = load_feedback()
weights = adjust_weights(feedback)

BRAND = {
    "name": "Brand Flow",
    "font": "Inter",
    "colors": ["#000000", "#FFFFFF"],
    "tone": "bold, minimal"
}

video_path = "data/sample.mp4"

audio = extract_audio(video_path)
transcription = transcribe(audio)
segments = analyze_segments(transcription)
scored = score_segments(segments, weights)

plan = generate_editing_plan(scored, BRAND)

with open("output/editing_plan.json", "w") as f:
    json.dump(plan, f, indent=2)

print("✅ Editing plan generated.")
from pipeline.render_video import cut_segments, merge_segments

segments_to_keep = plan["keep_segments"]

segment_files = cut_segments(video_path, segments_to_keep)
merge_segments(segment_files)

print("🎬 Final video generated at output/final.mp4")

add_captions(
    input_video="output/final.mp4",
    segments=plan["keep_segments"],
    brand={
        "font": "Inter-Bold",
        "colors": ["black", "white"]
    }
)

print("🎨 Branded video generated.")

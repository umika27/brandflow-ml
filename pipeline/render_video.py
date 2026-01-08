import subprocess
import json
import os

def cut_segments(video_path, segments, temp_dir="temp"):
    os.makedirs(temp_dir, exist_ok=True)
    segment_files = []

    for i, seg in enumerate(segments):
        out = f"{temp_dir}/seg_{i}.mp4"
        cmd = [
            "ffmpeg",
            "-y",
            "-ss", str(seg["start"]),
            "-i", video_path,
            "-t", str(seg["end"] - seg["start"]),
            "-vf", "scale=1080:1920:force_original_aspect_ratio=decrease",
            "-c:v", "libx264",
            "-preset", "fast",
            "-crf", "23",
            "-c:a", "aac",
            out
        ]
        subprocess.run(cmd, check=True)
        segment_files.append(out)

    return segment_files

def merge_segments(segment_files, output_path="output/final.mp4"):
    with open("temp/list.txt", "w") as f:
        for file in segment_files:
            f.write(f"file '{os.path.abspath(file)}'\n")

    cmd = [
        "ffmpeg",
        "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", "temp/list.txt",
        "-c", "copy",
        output_path
    ]

    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
def add_captions(
    input_video,
    segments,
    brand,
    output_path="output/final_branded.mp4"
):
    drawtext_cmds = []

    for seg in segments:
        text = seg["text"].replace("'", "").upper()
        drawtext_cmds.append(
            f"drawtext=fontfile=assets/fonts/{brand['font']}.ttf:"
            f"text='{text}':"
            f"fontcolor={brand['colors'][1]}:"
            f"fontsize=48:"
            f"x=(w-text_w)/2:"
            f"y=h-200:"
            f"enable='between(t,{seg['start']},{seg['end']})'"
        )

    filter_complex = ",".join(drawtext_cmds)

    cmd = [
        "ffmpeg",
        "-y",
        "-i", input_video,
        "-vf", filter_complex,
        "-c:a", "copy",
        output_path
    ]

    subprocess.run(cmd)
def add_logo(
    input_video,
    logo_path,
    output_path,
    position="top-right",
    opacity=0.6
):
    if position == "top-right":
        x = "W-w-80"
        y = "200"
    elif position == "bottom-right":
        x = "W-w-80"
        y = "H-h-300"

    cmd = [
        "ffmpeg",
        "-y",
        "-i", input_video,
        "-i", logo_path,
        "-filter_complex",
        f"[1]format=rgba,colorchannelmixer=aa={opacity}[logo];"
        f"[0][logo]overlay={x}:{y}",
        "-c:a", "copy",
        output_path
    ]

    subprocess.run(cmd, check=True)

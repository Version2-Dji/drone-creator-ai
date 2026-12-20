
"""
DRONE CREATOR AI
Video Analyzer v0.2
"""

import json
import subprocess
import argparse
from pathlib import Path


def analyze_video(video_path):
    path = Path(video_path)

    if not path.is_file():
        raise FileNotFoundError(f"Video nicht gefunden: {path}")

    command = [
        "ffprobe",
        "-v", "error",
        "-show_streams",
        "-show_format",
        "-of", "json",
        str(path)
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=True
    )

    data = json.loads(result.stdout)

    video_stream = next(
        (s for s in data["streams"] if s["codec_type"] == "video"),
        None
    )

    if video_stream is None:
        raise ValueError("Keine Videospur gefunden.")

    width = video_stream.get("width", 0)
    height = video_stream.get("height", 0)

    fps_text = video_stream.get("avg_frame_rate", "0/1")
    numerator, denominator = map(int, fps_text.split("/"))
    fps = round(numerator / denominator, 2) if denominator else 0

    duration = float(data["format"].get("duration", 0))
    size_mb = round(
        int(data["format"].get("size", 0)) / (1024 * 1024), 2
    )

    orientation = (
        "Portrait" if height > width
        else "Landscape" if width > height
        else "Square"
    )

    report = {
        "filename": path.name,
        "duration_seconds": round(duration, 2),
        "width": width,
        "height": height,
        "fps": fps,
        "orientation": orientation,
        "size_mb": size_mb,
        "tiktok_vertical": height > width,
        "status": "analyzed"
    }

    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Drone Creator Video Analyzer"
    )
    parser.add_argument("video", help="Pfad zur DJI-Videodatei")
    args = parser.parse_args()

    try:
        report = analyze_video(args.video)

        print("\n🚁 DRONE CREATOR VIDEO REPORT")
        print(json.dumps(report, indent=4, ensure_ascii=False))

        output = Path("video_analysis.json")
        output.write_text(
            json.dumps(report, indent=4, ensure_ascii=False),
            encoding="utf-8"
        )

        print(f"\nAnalyse gespeichert: {output}")

    except (
        FileNotFoundError,
        subprocess.CalledProcessError,
        ValueError,
        KeyError
    ) as error:
        print(f"Analysefehler: {error}")

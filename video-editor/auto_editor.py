
import argparse
import json
import subprocess
from pathlib import Path


def get_duration(video_path):
    result = subprocess.run(
        [
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "json",
            str(video_path)
        ],
        capture_output=True,
        text=True,
        check=True
    )

    duration = float(json.loads(result.stdout)["format"]["duration"])

    if duration <= 0:
        raise ValueError("Ungültige Videolänge.")

    return duration


def edit_video(input_path, output_path):
    source = Path(input_path)
    destination = Path(output_path)

    if not source.is_file():
        raise FileNotFoundError(
            f"Video nicht gefunden: {source}"
        )

    duration = get_duration(source)

    fade_duration = min(0.7, duration / 2)
    fade_start = max(0, duration - fade_duration)

    destination.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    video_filter = (
        "[0:v]split=2[bg][fg];"
        "[bg]scale=1080:1920:"
        "force_original_aspect_ratio=increase,"
        "crop=1080:1920,"
        "boxblur=20:10[background];"
        "[fg]scale=1080:1920:"
        "force_original_aspect_ratio=decrease,"
        "setsar=1[foreground];"
        "[background][foreground]"
        "overlay=(W-w)/2:(H-h)/2,"
        "fps=30,setsar=1,"
        f"fade=t=in:st=0:d={fade_duration},"
        f"fade=t=out:st={fade_start}:d={fade_duration},"
        "format=yuv420p[out]"
    )

    command = [
        "ffmpeg",
        "-y",
        "-i", str(source),
        "-filter_complex", video_filter,
        "-map", "[out]",
        "-map", "0:a?",
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "20",
        "-c:a", "aac",
        "-b:a", "192k",
        "-movflags", "+faststart",
        str(destination)
    ]

    print(f"🚁 Bearbeite: {source.name}")

    subprocess.run(
        command,
        check=True
    )

    print(f"✅ Fertig: {destination}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Drone Creator AI - TikTok Video Editor"
    )

    parser.add_argument(
        "input",
        help="Eingabevideo"
    )

    parser.add_argument(
        "output",
        help="Ausgabevideo"
    )

    args = parser.parse_args()

    try:
        edit_video(
            args.input,
            args.output
        )

    except (
        FileNotFoundError,
        subprocess.CalledProcessError,
        ValueError,
        KeyError
    ) as error:

        print(f"❌ Bearbeitungsfehler: {error}")
        raise SystemExit(1)

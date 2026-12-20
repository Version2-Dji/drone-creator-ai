
import json
import re
import sys
from pathlib import Path
from datetime import datetime, timezone


HASHTAGS = [
    "#DroneCreator",
    "#DJI",
    "#DroneFootage",
    "#Cinematic",
    "#AerialView",
    "#DroneVideo",
    "#TikTokDrones",
]


def describe_video(filename):
    name = Path(filename).stem
    words = re.sub(r"[_-]+", " ", name).strip()

    if not words:
        return "Ein beeindruckender Drohnenmoment"

    return words.replace("  ", " ").capitalize()


def generate_content(filename):
    description = describe_video(filename)

    hook_options = [
        "Warte, bis du diese Perspektive siehst! 🚁",
        "So sieht die Welt aus der DJI-Perspektive aus!",
        "Diese Drohnenaufnahme verdient mehr Aufmerksamkeit! 🔥",
    ]

    # Für jedes Video wird ein Hook aus dem Dateinamen abgeleitet.
    index = sum(ord(char) for char in filename) % len(hook_options)
    hook = hook_options[index]

    caption = (
        f"{description} 🚁\n\n"
        "Cinematic Perspektiven aus der Luft – aufgenommen mit DJI.\n"
        "Würdest du hier auch fliegen? Schreib es in die Kommentare!"
    )

    return {
        "account": "Drone Creator",
        "video": filename,
        "description": description,
        "style": "Cinematic + TikTok Viral",
        "hook": hook,
        "caption": caption,
        "hashtags": HASHTAGS,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "status": "Entwurf – vor Veröffentlichung prüfen"
    }


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Aufruf: python content_strategy.py VIDEO AUSGABE.json")
        raise SystemExit(1)

    video = sys.argv[1]
    output = Path(sys.argv[2])

    result = generate_content(video)

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(result, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print("TikTok-Content erstellt:")
    print("HOOK:", result["hook"])
    print("CAPTION:", result["caption"])
    print("HASHTAGS:", " ".join(result["hashtags"]))
    print("Gespeichert:", output)

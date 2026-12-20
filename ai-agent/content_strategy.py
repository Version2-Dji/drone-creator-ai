
"""
Drone Creator AI
Content Strategy Engine
Version 0.1
"""

import json
from datetime import datetime


def generate_content(description):
    description = description.strip()

    if not description:
        raise ValueError("Bitte eine Videobeschreibung eingeben.")

    hook = "Diese DJI-Aufnahme musst du sehen! 🚁"

    caption = (
        f"{description}\n\n"
        "Gefilmt mit DJI. Welche Aufnahme gefällt dir am besten?"
    )

    hashtags = [
        "#DroneCreator",
        "#DJI",
        "#DroneFootage",
        "#DronePhotography",
        "#Cinematic",
        "#AerialView",
    ]

    return {
        "account": "Drone Creator",
        "description": description,
        "hook": hook,
        "caption": caption,
        "hashtags": hashtags,
        "created_at": datetime.now().isoformat(),
    }


if __name__ == "__main__":
    print("🚁 DRONE CREATOR AI")
    print("-------------------")

    video = input("Was ist auf deinem DJI-Video zu sehen? ")

    result = generate_content(video)

    print("\n--- DEIN TIKTOK CONTENT ---")
    print("HOOK:", result["hook"])
    print("\nCAPTION:", result["caption"])
    print("\nHASHTAGS:", " ".join(result["hashtags"]))

    with open("content_output.json", "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4, ensure_ascii=False)

    print("\nContent erfolgreich erstellt!")

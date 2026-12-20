
import os
import io
from pathlib import Path

from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload

FOLDER_ID = "12GSxF9FsqbecAULfClSx2vwn93KMfqVm"
OUTPUT_DIR = Path("downloads")

def download_videos():
    credentials_json = os.environ.get(
        "GOOGLE_SERVICE_ACCOUNT_JSON"
    )

    if not credentials_json:
        raise RuntimeError("Google-Zugangsdaten fehlen.")

    credentials = service_account.Credentials.from_service_account_info(
        __import__("json").loads(credentials_json),
        scopes=["https://www.googleapis.com/auth/drive.readonly"]
    )

    service = build("drive", "v3", credentials=credentials)

    OUTPUT_DIR.mkdir(exist_ok=True)

    results = service.files().list(
        q=f"'{FOLDER_ID}' in parents and trashed = false",
        fields="files(id, name, mimeType)",
        pageSize=100
    ).execute()

    files = results.get("files", [])
    videos = [
        f for f in files
        if f["mimeType"].startswith("video/")
    ]

    for video in videos:
        destination = OUTPUT_DIR / video["name"]

        request = service.files().get_media(
            fileId=video["id"]
        )

        with io.FileIO(destination, "wb") as file:
            downloader = MediaIoBaseDownload(file, request)
            done = False

            while not done:
                _, done = downloader.next_chunk()

        print(f"Video heruntergeladen: {video['name']}")

    if not videos:
        print("Keine Videos im Eingangsordner gefunden.")

if __name__ == "__main__":
    download_videos()

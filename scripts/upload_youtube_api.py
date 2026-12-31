#!/usr/bin/env python3
"""Upload a post's main video + Short to Lesser Known Singapore via the
YouTube Data API (resumable upload, plain requests only).

Usage (from the repo root, Git Bash):
  python scripts/upload_youtube_api.py <slug>            # unlisted
  python scripts/upload_youtube_api.py <slug> --public   # public
  python scripts/upload_youtube_api.py whoami            # check token channel
  python scripts/upload_youtube_api.py <slug> --dry-run  # metadata only

Reads, for <slug>:
  preview-motion/<slug>-web.mp4, preview-motion/<slug>-short-web.mp4
  preview-motion/<slug>-thumbnail.jpg, ...-short-thumbnail.jpg
  docs/youtube_helper/<slug>-youtube.txt  (title/description, staged step 9)
Token: scripts/.youtube-token.json (gitignored; LKS channel token).
Captions (.srt) are not uploaded: token scopes are youtube.upload +
youtube.readonly; captions.insert needs a wider scope. Add in Studio.
"""
import json
import os
import re
import sys
import time

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN = os.path.join(ROOT, "scripts", ".youtube-token.json")
EXPECTED_CHANNEL = "UCmDpGtHr-m17ZAoBJnF5Gkw"  # Lesser Known Singapore
CHUNK = 8 * 1024 * 1024


def access_token():
    tok = json.load(open(TOKEN, encoding="utf-8"))
    if tok.get("access_token") and tok.get("expires_at", 0) > time.time() + 60:
        return tok["access_token"]
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": tok["client_id"],
        "client_secret": tok["client_secret"],
        "refresh_token": tok["refresh_token"],
        "grant_type": "refresh_token",
    }, timeout=60)
    r.raise_for_status()
    data = r.json()
    tok["access_token"] = data["access_token"]
    tok["expires_at"] = time.time() + data.get("expires_in", 3600)
    json.dump(tok, open(TOKEN, "w", encoding="utf-8"))
    return tok["access_token"]


def headers():
    return {"Authorization": f"Bearer {access_token()}"}


def whoami():
    r = requests.get("https://www.googleapis.com/youtube/v3/channels",
                     params={"part": "snippet", "mine": "true"},
                     headers=headers(), timeout=60)
    r.raise_for_status()
    item = r.json()["items"][0]
    print("token channel:", item["id"], "-", item["snippet"]["title"])
    if item["id"] != EXPECTED_CHANNEL:
        raise SystemExit(f"ABORT: expected {EXPECTED_CHANNEL}")


def parse_helper(slug):
    path = os.path.join(ROOT, "docs", "youtube_helper", f"{slug}-youtube.txt")
    text = open(path, encoding="utf-8").read()
    out = {}
    for key, marker in [("main", "=== FULL VIDEO ==="), ("short", "=== SHORT ===")]:
        part = text.split(marker, 1)[1].split("\n---", 1)[0]
        title = re.search(r"Title:\n(.+)", part).group(1).strip()
        desc = part.split("Description:\n", 1)[1].strip()
        desc = desc.replace(" [REVIEW CREDIT]", "")
        out[key] = (title, desc)
    return out


def upload(path, title, description, privacy):
    size = os.path.getsize(path)
    body = {
        "snippet": {"title": title, "description": description,
                    "categoryId": "27", "defaultLanguage": "en"},
        "status": {"privacyStatus": privacy,
                   "selfDeclaredMadeForKids": False,
                   "containsSyntheticMedia": True},
    }
    init = requests.post(
        "https://www.googleapis.com/upload/youtube/v3/videos",
        params={"uploadType": "resumable", "part": "snippet,status"},
        headers={**headers(),
                 "Content-Type": "application/json; charset=UTF-8",
                 "X-Upload-Content-Length": str(size),
                 "X-Upload-Content-Type": "video/mp4"},
        data=json.dumps(body), timeout=60)
    init.raise_for_status()
    session = init.headers["Location"]
    print(f"{os.path.basename(path)}: {size} bytes, session opened", flush=True)
    sent, resp = 0, None
    with open(path, "rb") as fh:
        while sent < size:
            chunk = fh.read(CHUNK)
            end = sent + len(chunk) - 1
            for attempt in range(5):
                resp = requests.put(
                    session,
                    headers={"Content-Length": str(len(chunk)),
                             "Content-Range": f"bytes {sent}-{end}/{size}"},
                    data=chunk, timeout=300)
                if resp.status_code in (200, 201):
                    sent = size
                    break
                if resp.status_code == 308:
                    sent = end + 1
                    break
                print(f"chunk {sent}: HTTP {resp.status_code}, retry {attempt + 1}", flush=True)
            else:
                raise RuntimeError(f"chunk at {sent} failed after retries")
            print(f"progress: {int(sent / size * 100)}%", flush=True)
    vid = resp.json()["id"]
    print("uploaded:", vid, "https://youtu.be/" + vid)
    return vid


def set_thumbnail(vid, path):
    with open(path, "rb") as fh:
        r = requests.post(
            "https://www.googleapis.com/upload/youtube/v3/thumbnails/set",
            params={"videoId": vid, "uploadType": "media"},
            headers={**headers(), "Content-Type": "image/jpeg"},
            data=fh.read(), timeout=120)
    print("thumbnail", vid, "HTTP", r.status_code)
    if r.status_code not in (200, 201):
        print(r.text[:500])


def readback(vid):
    r = requests.get("https://www.googleapis.com/youtube/v3/videos",
                     params={"part": "status,snippet", "id": vid},
                     headers=headers(), timeout=60)
    r.raise_for_status()
    item = r.json()["items"][0]
    print("readback:", item["snippet"]["channelId"],
          item["status"]["privacyStatus"], item["snippet"]["title"])


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        raise SystemExit(__doc__)
    if args[0] == "whoami":
        whoami()
        return
    slug = args[0]
    meta = parse_helper(slug)
    pm = os.path.join(ROOT, "preview-motion")
    files = {k: os.path.join(pm, f"{slug}{s}") for k, s in [
        ("main", "-web.mp4"), ("short", "-short-web.mp4"),
        ("main_thumb", "-thumbnail.jpg"), ("short_thumb", "-short-thumbnail.jpg")]}
    if "--dry-run" in sys.argv:
        for key in ("main", "short"):
            print(f"--- {key}: {meta[key][0]}")
        for k, p in files.items():
            print(k, p, os.path.getsize(p) if os.path.exists(p) else "MISSING")
        return
    for p in files.values():
        if not os.path.exists(p):
            raise SystemExit(f"MISSING: {p}")
    whoami()
    privacy = "public" if "--public" in sys.argv else "unlisted"
    main_id = upload(files["main"], meta["main"][0], meta["main"][1], privacy)
    set_thumbnail(main_id, files["main_thumb"])
    readback(main_id)
    short_desc = meta["short"][1].replace(
        "<paste the main video's URL here after uploading it>",
        "https://youtu.be/" + main_id)
    short_id = upload(files["short"], meta["short"][0], short_desc, privacy)
    set_thumbnail(short_id, files["short_thumb"])
    readback(short_id)
    print("MAIN https://youtu.be/" + main_id)
    print("SHORT https://youtube.com/shorts/" + short_id)


if __name__ == "__main__":
    main()

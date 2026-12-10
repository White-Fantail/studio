"""Validate public Fanstage catalog v1. Run from any working directory."""
import json
import re
from pathlib import Path

def require(condition, message):
    if not condition:
        raise ValueError(message)

def safe_id(value):
    return isinstance(value, str) and bool(re.fullmatch(r"[A-Za-z0-9_-]+", value))

def read(root, rel):
    require(isinstance(rel, str) and bool(re.fullmatch(r"[A-Za-z0-9_/-]+(?:\.[A-Za-z0-9_-]+)*\.json", rel)), f"Invalid path: {rel}")
    path = (root / rel).resolve()
    require(root in path.parents and path.is_file(), f"Missing or unsafe file: {rel}")
    return json.loads(path.read_text(encoding="utf-8"))

def validate_catalog(root):
    root = Path(root).resolve()
    m = read(root, "manifest.json")
    require(m["schemaVersion"] == 1 and type(m["version"]) is int and m["version"] > 0, "Invalid manifest version")
    artists = read(root, m["artistsPath"])
    artist_ids = {a["id"] for a in artists}
    require(len(artist_ids) == len(artists) and all(safe_id(a["id"]) and isinstance(a["name"], str) and a["name"].strip() for a in artists), "Invalid artist list")
    seen = set()
    for e in m["songs"]:
        s = read(root, e["path"])
        label = s.get("id", "<missing ID>")
        require(e["id"] == s["id"] and e["revision"] == s["revision"] and type(s["revision"]) is int and s["revision"] > 0, f"{label}: invalid revision or manifest mismatch")
        require(safe_id(label) and label not in seen, f"{label}: invalid or duplicate song ID")
        seen.add(label)
        require(s["artistID"] in artist_ids and isinstance(s["title"], str) and s["title"].strip() and isinstance(s["note"], str) and s["note"].strip(), f"{label}: missing artist/title/note")
        require(s["kind"] in {"demo", "preview", "chant", "guide"}, f"{label}: invalid kind")
        require(type(s["durationMs"]) is int and (0 if s["kind"] == "guide" else 1000) <= s["durationMs"] <= 3600000, f"{label}: invalid duration")
        require((s["kind"] == "demo" and s["youtubeID"] is None) or (isinstance(s["youtubeID"], str) and bool(re.fullmatch(r"[A-Za-z0-9_-]{11}", s["youtubeID"]))), f"{label}: invalid video ID")
        cues = s["cues"]
        require(isinstance(cues, list), f"{label}: cues must be an array")
        if s["kind"] == "guide":
            require(not cues and not s.get("leaderboardID"), f"{label}: guide-only entry cannot have cues or leaderboard")
            continue
        require(len({c["id"] for c in cues}) == len(cues), f"{label}: duplicate cues")
        require(any(c["role"] == "fan" for c in cues), f"{label}: no fan cues")
        require([c["startMs"] for c in cues] == sorted(c["startMs"] for c in cues), f"{label}: unsorted cues")
        for c in cues:
            require(isinstance(c["id"], str) and c["id"] and type(c["startMs"]) is int and 0 <= c["startMs"] < s["durationMs"], f"{label}: invalid cue start/ID")
            require(isinstance(c["text"], str) and c["text"].strip() and c["role"] in {"fan", "guide"}, f"{label}: invalid cue text/role")
            if c.get("endMs") is not None:
                require(type(c["endMs"]) is int and c["startMs"] < c["endMs"] <= s["durationMs"], f"{label}: invalid cue end")
            if c.get("pronunciation") is not None:
                require(isinstance(c["pronunciation"], str), f"{label}: invalid pronunciation")
    require(seen, "Empty catalog")
    return m["version"], len(artists), len(seen)

if __name__ == "__main__":
    v,a,s = validate_catalog(Path(__file__).resolve().parent)
    print(f"Catalog v{v}: {a} artists, {s} valid entries")

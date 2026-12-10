"""Validate the public v1 catalog. Run from any working directory."""
import json
import re
from pathlib import Path
root = Path(__file__).resolve().parent
def read(rel):
    assert re.fullmatch(r"[A-Za-z0-9_/-]+(?:\.[A-Za-z0-9_-]+)*\.json", rel), rel
    path = (root / rel).resolve()
    assert root in path.parents and path.is_file(), rel
    return json.loads(path.read_text(encoding="utf-8"))
m = read("manifest.json")
assert m["schemaVersion"] == 1 and type(m["version"]) is int and m["version"] > 0
artists = read(m["artistsPath"])
artist_ids = {a["id"] for a in artists}
assert len(artist_ids) == len(artists) and all(a["name"] for a in artists)
seen = set()
for e in m["songs"]:
    s = read(e["path"])
    assert e["id"] == s["id"] and e["revision"] == s["revision"] and s["revision"] > 0
    assert s["id"] not in seen and re.fullmatch("[A-Za-z0-9_-]+", s["id"])
    seen.add(s["id"])
    assert s["artistID"] in artist_ids and s["title"] and s["note"]
    assert s["kind"] in {"demo", "preview", "chant"}
    assert 1000 <= s["durationMs"] <= 3600000
    assert (s["kind"] == "demo" and s["youtubeID"] is None) or re.fullmatch("[A-Za-z0-9_-]{11}", s["youtubeID"])
    cues = s["cues"]
    assert len({c["id"] for c in cues}) == len(cues)
    assert any(c["role"] == "fan" for c in cues)
    assert [c["startMs"] for c in cues] == sorted(c["startMs"] for c in cues)
    for c in cues:
        assert type(c["startMs"]) is int and 0 <= c["startMs"] < s["durationMs"]
        assert c["text"] and c["role"] in {"fan", "guide"}
assert seen
print(f"Catalog v{m['version']}: {len(artists)} artists, {len(seen)} valid charts")

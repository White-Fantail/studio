# Fanstage verified authoring data

This public area contains only explicitly reviewed, redistribution-authorized authoring records. It is distinct from the app catalog in ../manifest.json and ../songs/.

Per song, use `<artistID>/<songID>/`:

- `song.json`: schemaVersion, public artist identity, song ID and title.
- `standard.json`: schemaVersion and the verified official-guide chant standard, with source video ID, duration and cue times. Absent until the standard is verified.
- `videos.json`: schemaVersion, selectedVideo and a map keyed by YouTube ID (or offline). Each entry contains the reviewed video-relative cue chart and, when the corresponding standard is also verified, its measured sync and standardVersion fingerprint. Absent until at least one video is reviewed.

All times are integer milliseconds. Existing reviewed entries remain available when an editor saves a new unreviewed draft privately. Research notes, OCR candidates, unreviewed standards, unreviewed video timings, local working copies, and private information must never be committed here.

Saving verified authoring files does not update the app's manifest or published chart revisions. The separate app publication workflow performs its own checks.

The local Fanstage editor keeps private drafts as separate song files on the user's Mac and reads this public directory for verified records. No private draft migration is performed into this repository.

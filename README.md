# White Fantail Studio

A dependency-free, static website for the studio's app portfolio. Only public marketing, privacy and support content belongs here; game code remains in private app repos.

## Public routes

- https://white-fantail.github.io/studio/ — studio homepage
- https://white-fantail.github.io/studio/unbound/ — 2048: Unbound overview
- https://white-fantail.github.io/studio/unbound/privacy/ — app-specific privacy policy
- https://white-fantail.github.io/studio/unbound/help/ — app-specific help and support

- https://white-fantail.github.io/studio/critical/ — Critical: Chain Reaction overview
- https://white-fantail.github.io/studio/critical/privacy/ — app-specific privacy policy
- https://white-fantail.github.io/studio/critical/help/ — app-specific help and support

- https://white-fantail.github.io/studio/pigment/ — Pigment overview
- https://white-fantail.github.io/studio/pigment/privacy/ — app-specific privacy policy
- https://white-fantail.github.io/studio/pigment/help/ — app-specific help and support

- https://white-fantail.github.io/studio/draftfront/ — Draft Front overview
- https://white-fantail.github.io/studio/draftfront/privacy/ — app-specific privacy policy
- https://white-fantail.github.io/studio/draftfront/help/ — app-specific help and support

GitHub Pages: Settings → Pages → Deploy from a branch → main → /(root). No build system or third-party analytics. All local links are relative to work on the project site and local previews.

## Add another app

Create `<app>/index.html`, `<app>/privacy/index.html` and `<app>/help/index.html`. Reuse `assets/studio.css`, add a card to the homepage and update the app's public URLs/App Store Connect fields. Verify the app-specific policy against the actual app data practices. Keep public links working for already-released versions; do not remove old sites without a migration plan.

Support uses public Studio issues (no sensitive information). An approved private support email can be added later. Preview with `python3 -m http.server 8000` from the repository root.

## Fanstage

- https://white-fantail.github.io/studio/fanstage/ — overview
- https://white-fantail.github.io/studio/fanstage/privacy/ — privacy
- https://white-fantail.github.io/studio/fanstage/help/ — help
- https://white-fantail.github.io/studio/fanstage/data/manifest.json — public chart catalog

See [catalog maintenance](fanstage/data/README.md).

# tango-kippu-audio (private)
Native deck clip library for the app (CR247, D326). Private study material: never share (D45).
- `public/d/<deck>/<lv>/<nnn>.mp3`: bundles of ~1 MB, plain concatenated mp3 (mono, 24 kHz, 32 kbps); every clip is a standalone slice.
- `public/index/n1..n5.json`: one row per clip `{id, d, lv, b, o, n, t, ja, en, w}`; `id` = `<deck>:<note_id>` is the STABLE clip id (bundle path and offset can change on a rebuild, resolve through the index). `manifest.json` = bundle → [bytes, sha256].
- Built by the project tools `tools/deckaudio/` (portable: the 3.0 PC app runs the same packer). Report: project `archive/reports/deck-audio-2026-12-12/`.
- Served by the Worker `tango-kippu-decks` (no public URL) through the app Worker's service binding at `/deck/*`. Interim until 3.0 holds the files locally.

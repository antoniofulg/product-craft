# Sources

Original maintainer workflow and stdlib transcript helper authored by Antonio
Fulgêncio for the `product-craft` repository (CC BY 4.0).

## External integrations (runtime optional)

- **YouTube public captions (Innertube public player endpoint):** fetched at
  runtime only for publicly playable videos without cookies, login, paywall, or
  CAPTCHA bypass.
- **`yt-dlp` (optional external CLI fallback, not bundled):** invoked only if
  already installed on `PATH`, always with `--ignore-config` and
  `--skip-download` for public subtitles only.
- **`ego-browser` / active browser session (optional):** reads only visible
  transcript panels, text captions, or official transcript exports on pages the
  user is already legitimately signed into; never inspects page source or
  network streams to extract or download videos.
- **Local transcription (optional, e.g., `whisper` / `faster-whisper`, not
  bundled):** invoked only on user-supplied local media files after explicit
  user approval.

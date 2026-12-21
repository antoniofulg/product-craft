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

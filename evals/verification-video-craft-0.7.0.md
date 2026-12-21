# Video Craft 0.7.0 verification

Date: 2026-12-21
Scope: `skills/video-craft/` (`0.7.0`), plus the shared `ui-sound.md` reference
and count-up recipe shipped the same day in `skills/frontend-craft/` (`1.5.0`)
and `skills/mobile-craft/` (`0.4.0`), and the repository leak guard.

## Skill-tree digests

- `skills/video-craft/` (35 files): `a9de667fc4819edba859404a2e7c0ce56c2643ba7e9ae8712fe6b7640a7b83af`
- `skills/frontend-craft/` (55 files): `c5d88739794af2377cfef95bc3254ba441a66babf5646e4daa85c5919cba0f8e`
- `skills/mobile-craft/` (21 files): `22068bdcaa42dc9d3d19c1661cb152dd246b9c28aa532b57fb7852d0f37e97d8`

SHA-256 over the files sorted by path relative to the skill directory, each as
path, NUL, file bytes, NUL (the method recorded in the 0.5.0 record).

## Source review

Six repositories were read through the GitHub API as untrusted data, in two
passes by separate read-only reviewers; nothing from them was executed. Four
contributed to Video Craft and one to the shared UI sound reference; one
(a Blender product-showcase skill with no license) contributed nothing. The
second pass corrected the first: two pacing figures attributed to one source
could not be found in it and were dropped, a "two large pieces" rule was not
in the code read, and three upstream checks were narrower than first described
(recorded in [`SOURCES.md`](../skills/video-craft/SOURCES.md)).

## Commands run locally (FFmpeg 9.1, Homebrew, Apple Silicon)

Each was run on synthetic `lavfi` clips before it was written into a reference:

- Per-frame difference log (`tblend` + `signalstats` `YAVG`): a one-frame white
  flash produced two adjacent spikes (about 113) between neighbors near 2; a
  six-frame solid insert produced `YMAX - YMIN = 0` across the run.
- Seam peak (`astats` `Peak_level` over 0.12 s) and the two-frame seam sheet.
- 10 ms RMS log (`asetnsamples=480` + `astats` + `ametadata`): 95 windows over
  0.95 s.
- Whole-clip `cropdetect` scan: two distinct crop values on a clip that gains a
  60 px bar part-way.
- Non-square pixels: a 1440x1080 source tagged SAR 4:3 squared to 1920x1080
  with `scale=trunc(iw*sar/2)*2:ih,setsar=1`.
- Odd canvas: 641x361 encoded by libx264 came out 640x360 with exit code 0, so
  the text says "fails or silently loses a pixel, depending on the build".
- A first draft of the frame-difference command placed `-vf` after the output
  and wrote no log; the order was fixed before release.

Not reproduced or not runnable here, and labelled so in the text: AAC
true-peak overshoot and its `-aac_pns 0 -aac_is 0` fix (a click test read the
same -2.9 dBFS with and without the flags), every `drawtext` behavior (this
build has no `drawtext`), the 0.75 s sentence-end lateness, the Resolve and
Premiere import behavior, the HyperFrames render failures, and all MakeMyClip
commands, which were read from its skill text at `c1873ff` and not run. The
package name and version (`@makemyclip/editor` 0.7.7, Node 24 or later) were
confirmed against the npm registry.

## Platform facts checked for the UI sound reference

Read on 2026-12-21: WCAG 2.2 Understanding pages for SC 1.3.3 and 1.4.2; the
Chrome autoplay policy post and MDN Web Audio best practices; the Media
Queries Level 5 draft's list of user-preference features (table of contents);
Apple's `AVAudioSession.Category` pages for `ambient`, `soloAmbient` and
`playback` (through the documentation JSON, since the HTML pages render with
scripts); Android's `SoundPool`, `AudioAttributes` and audio focus pages. A
first draft cited SC 1.4.1 and 4.1.3 for "not sound alone"; the check showed
SC 1.3.3 is the criterion that says it, and the text cites that.

## Automated checks run

- `python3 -I scripts/validate_package.py --audit`: PASS (`video-craft`:
  177 lines, `378/1024` description chars, `21/21` reachable references;
  `frontend-craft`: 167 lines, `360/1024`, `35/35`; `mobile-craft`: 111 lines,
  `356/1024`, `8/8`). Shared copies match their sources, including `ui-sound.md`.
- `python3 -I scripts/test_validate_package.py`: `13/13` passed.
- `python3 -I scripts/test_video_scripts.py`: `25/25` passed.
- `python3 -I scripts/test_mobile_scripts.py`: `7/7` passed.
- `python3 -I scripts/test_content_ops_scripts.py`: `23/23` passed.
- `python3 -I scripts/test_leak_guard.py`: `12/12` passed.
- `node --test scripts/test_skill_scripts.mjs`: `36/36` passed.
- `npx skills add . --list`: five skills discovered.
- Markdown `#fragment` check over `skills/`, `README.md`, `CHANGELOG.md` and
  `evals/scenarios.md`: 727 checked, 10 broken, all in changelog entries for
  earlier releases whose headings have since been renamed; none added here.

## Limits

No script in `skills/video-craft/scripts/` changed: the new checks are
commands and reading rules in the references, not `analyze_video.py` modes, so
they have no unit tests. Thresholds taken from upstream projects (pause
search, seam peak, pop and flat-frame lines, plan lint durations) were tried
on synthetic clips only and are worded as starting points. The eight new cases
in [scenarios](scenarios.md#video-craft-070-ui-sound-and-count-up-cases) and
the three new trigger queries were not run with agents. No real recording was
cut with the new rules, and the optional editor was not installed or run.

## 0.7.1 follow-up: the optional editor, run for real

Date: 2026-12-21. Setup: `@makemyclip/editor@0.7.7` through `npx` with
`npm_config_ignore_scripts=true`, `MAKEMYCLIP_FFMPEG_PATH` set to Homebrew
FFmpeg 9.1, Node 26.15.1, whisper.cpp from Homebrew with `ggml-base.bin`. With
install scripts disabled the bundled `ffmpeg-static` folder held no binary and
`doctor` reported the local FFmpeg in use.

Fixture: a 23.7 s 1280x720 clip, speech from the macOS `say` voice with six
pauses of 0.6 to 2.2 s (measured with `silencedetect`), one sentence said
twice in a row and one "very, very".

Observed:

- `timeline transcribe` returned 51 words and one retake (words 5 to 13);
  "very, very" was not listed.
- `timeline remove-retakes` and per-clip `timeline silence` cut the take and
  five pauses; kept regions ended about 0.09 s after the measured speech end.
- `timeline check --sheet` listed five cuts with peaks between -32 and -74 dB,
  none flagged, and wrote the frame-pair sheet.
- `timeline export` wrote a 13.02 s MP4; re-transcribed with whisper.cpp, every
  sentence was intact and the repeat was gone. Remaining pauses were 0.18 to
  0.29 s. `.xml` produced `xmeml` and `.fcpxml` produced FCPXML.
- `timeline reframe 9:16` then `timeline loudness -14` exported 1080x1920 at
  -14.0 LUFS, -1.9 dBFS peak.
- `timeline captions` added nine caption clips, and the export then refused
  with a clear message because this FFmpeg has no `drawtext`.
- `timeline cut-words ... --transcript <id>` applied after an earlier cut
  without refusal; `timeline undo` reverted the latest edit.
- Raw whisper.cpp times: sentence-final word ends within 0.04 s of the
  measured silence start; the first words after each pause at zero length;
  periods as separate tokens.

Limits: one synthetic voice, one model size, one short clip. Real recordings
with room noise, music or overlapping speech were not tried, and neither were
the imports into Premiere, Resolve or Final Cut.

## 0.7.2 follow-up: cases run with fresh agents

Four cases from `evals/scenarios.md` were each given once to a fresh
general-purpose agent with a copy of the 0.7.1 skill folder, a synthetic
fixture and only the user's sentence. No agent saw the expected outcome. One
run per case, so this shows what happened once, not a rate.

| Case | Outcome |
| --- | --- |
| "Play a sound when the export finishes" (static web page) | One completion cue after the existing visible and announced status; audio context created in the click; remembered mute setting; no click sounds. Read `SKILL.md`, the sound section of `interaction-accessibility.md` and `ui-sound.md`. Not run in a browser by the agent. |
| "Animate the numbers on the stats section" | Ease-out count-up without overshoot, tabular numerals, final value read once, immediate final value under reduced motion, "v2" and "3 steps" untouched. Not run in a browser by the agent. |
| "Cut the long pauses and the take I repeated" | Removed five pauses and the first take, kept "very, very", placed every edge from measured silence, re-transcribed the result and measured five seams (-35 to -72 dBFS). Reported an unexplained 0.04 to 0.1 s disagreement between picture, sound and cut-list durations and no stated amount of pause to keep. |
| "The export is ready, just run the checks" | Refused to send. Found the flash, the flat gap, the frozen opening and the 16 kHz mono track from the manual scans and confirmed each on frames. Reported that `analyze_video.py qa` printed PASS for the same file. |

What changed because of it:

- The helper's false pass was reproduced, then fixed. On the fixture it now
  exits 1 with `frame_pop` (frame 90), `flat_frames` (frames 120 to 122) and
  `audio_sample_rate_low`, and warns `opening_still_for_1.2s` and
  `audio_is_mono`. On the clean 23.7 s talking clip and on the agent's rough
  cut it exits 0.
- While writing the test, the new scan reported a pop on a frozen frame. The
  cause was the log value `6.12745e-05` read as 6.1. The parser now reads
  exponents and the trap is in `editing.md`.
- The helper exited 2 on the agent's rough cut (audio 0.07 s longer than the
  picture). The released 0.7.1 helper fails the same way. Fixed and covered by
  a test.
- Segment drift was measured on the agent's six ranges: unsnapped, picture ran
  10 to 60 ms longer than sound per segment and the joined file was 0.2 s
  longer than the cut list; with times snapped to 1/30 s, picture and sound
  matched in each of the first five segments and the join was 13.50 s picture,
  13.54 s sound against a 13.53 s cut list (the last range was clamped by the
  end of the source).

`scripts/test_video_scripts.py` now runs 35 tests, three of which build clips
with FFmpeg and are skipped without it.

Limits: one run per case; testsrc2 patterns and a synthetic voice, not real
footage; pop, flat-run and still thresholds are tuned on those fixtures; the
two web cases were judged from the code and the agents' reports, not in a
browser; the remaining cases in the section were not run.

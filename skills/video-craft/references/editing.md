# Editing with FFmpeg

Read for the rough cut and the final encode of footage-first videos: talking
heads and screen recordings. Graphics-first videos are built in HyperFrames
([motion](motion.md)). This reference covers cuts, reframing, previews, export
and verification. Captions are in [captions](captions.md), sound in
[audio](audio.md), web loops and embeds in [web](web.md).

Conventions: inputs come from `raw/` and are never written to; outputs go to
`projects/<slug>/work/` (see [workspace](workspace.md)). Commands use
placeholders. FFmpeg flags are stable but check `ffmpeg -h` or the
[docs](https://ffmpeg.org/ffmpeg.html) when a build behaves differently
(checked 2026-11-11).

## Probe and normalize first

```bash
ffprobe -v error -show_entries stream=codec_name,pix_fmt,color_space,color_primaries,color_transfer,color_range,width,height,r_frame_rate,avg_frame_rate,sample_rate:format=duration -of json <in.mp4>
```

Phone and screen recordings are often variable frame rate (`r_frame_rate` and
`avg_frame_rate` differ). Cut points then drift against audio. Convert each
source once to a constant-rate SDR BT.709 working copy and cut from that:

```bash
ffmpeg -i <raw.mov> -fps_mode cfr -r 30 -c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -c:a aac -ar 48000 -b:a 192k work/<clip>_cfr.mp4
```

FFmpeg applies rotation metadata automatically. Pick one frame rate for the
whole project (30 for most social work; keep 24 or 25 only when the footage or
brand calls for it) and do not mix.

### Source traps to clear at the probe

Hand-built filtergraphs fail quietly on a few source shapes. Check for each
before the first cut (trap list adapted from the MakeMyClip editor's bug notes,
MIT; see SOURCES; the first one was reproduced locally on FFmpeg 9.1):

- **Non-square pixels:** when `sample_aspect_ratio` is not `1:1` (1440x1080
  anamorphic HDV, some DV and broadcast files), a crop or scale computed from
  `iw`/`ih` squeezes the picture. Square the pixels first, in the working copy:
  `-vf "scale=trunc(iw*sar/2)*2:ih,setsar=1"`.
- **Odd dimensions:** 4:2:0 encoding needs even width and height. Depending on
  the build, an odd canvas fails in libx264 or silently loses a pixel (641x361
  came out 640x360 here). Compute every crop and canvas as an even number, and
  do not let `force_divisible_by=2` round a side under 2 px down to zero.
- **Resolution change mid-clip:** a recording that switches size part-way
  (screen share, some phone captures) makes FFmpeg rebuild the filtergraph and
  can drop frames at the switch. Compare the first and last frame sizes; when
  they differ, re-encode the source to one size before any other filter.
- **Sources at different levels:** see
  [audio](audio.md#match-clip-levels-before-the-program-loudness); normalizing
  the joined file keeps the jump between a quiet and a loud source.
- **Stills and very short pieces:** loop a still explicitly (`-loop 1 -t <s>`)
  instead of relying on a low input frame rate, and refuse any card or segment
  shorter than one frame at the project rate (33 ms at 30 fps): a zero-frame
  piece can hang or vanish in the join.

### HDR to SDR tone-mapping and color tags

Modern iPhones and mirrorless cameras frequently record 10-bit HDR
(`pix_fmt` such as `yuv420p10le`/`p010le`, `color_space` `bt2020nc`, and
`color_transfer` `smpte2084` [PQ] or `arib-std-b67` [HLG]). Dropping HDR
footage straight into `-pix_fmt yuv420p` without tone-mapping exports
washed-out, grey or blown-out video.

When the probe shows PQ, HLG or `bt2020nc`, tone-map explicitly to SDR BT.709
during normalization (requires an FFmpeg build with `libzimg`/`zscale`; swap
`tonemap=hable` for `tonemap=mobius` if highlights on bright UI or skin need
smoother roll-off):

```bash
ffmpeg -i <raw_hdr.mov> -fps_mode cfr -r 30 \
  -vf "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p" \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -c:v libx264 -crf 16 -preset fast -c:a aac -ar 48000 -b:a 192k work/<clip>_sdr_cfr.mp4
```

Always write explicit BT.709 output tags (`-colorspace bt709 -color_primaries
bt709 -color_trc bt709 -color_range tv`) on SDR encodes so QuickTime, Apple
devices and social transcoders agree on gamma and range.

### Optional grading, stabilization and multicam

- **3D LUT grading:** apply a `.cube` LUT in SDR BT.709 space (after
  tone-mapping if the source was HDR): `-vf "lut3d=file=<look.cube>:interp=tetrahedral"`.
- **Two-pass stabilization:** for shaky handheld footage (requires an FFmpeg
  build with `libvidstab`), detect camera motion first and transform with a
  light zoom to hide warped edges:
  `ffmpeg -i <in.mp4> -vf "vidstabdetect=shakiness=5:result=work/trf.trf" -f null -`
  then `ffmpeg -i <in.mp4> -vf "vidstabtransform=input=work/trf.trf:smoothing=10:zoom=5,unsharp=5:5:0.8:3:3:0.4" -c:a copy work/stab.mp4`.
- **Multicam alignment:** extract 16 kHz mono scratch WAVs from each angle,
  find the exact sample lag via audio-waveform cross-correlation, and trim each
  camera stream to a shared zero point before building the EDL.

## Trim and join

```bash
# Frame-accurate trim, re-encoded. Input-side -ss/-to seeks fast and is exact when re-encoding.
ffmpeg -ss 00:00:12.500 -to 00:00:31.000 -i <in.mp4> -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k work/cut.mp4

# Join clips that share codec, size, frame rate and sample rate (no re-encode).
# list.txt lines:  file 'cut_01.mp4'
ffmpeg -f concat -safe 0 -i list.txt -c copy work/joined.mp4

# Join mixed sources (re-encodes).
ffmpeg -i a.mp4 -i b.mp4 -filter_complex "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" work/joined.mp4
```

`-c copy` trims land only on keyframes, so use it for storage, not for edit
points. Speed changes: `-vf setpts=PTS/2 -af atempo=2` doubles speed; keep
sped-up waits honest and visible in demos ([demo](demo.md)).

### Cut and transition invariants

Follow these six invariants on every edit so cuts stay click-free, frame-locked
and crisp:

- **~30 ms audio fades on every hard cut:** apply
  `afade=t=in:d=0.03,afade=t=out:st=<dur-0.03>:d=0.03` on each cut segment so
  waveform discontinuities never click or pop. Skip the fade at a
  **through-edit**, where both sides continue the same source with no time
  jump (a split made only to change zoom or add an overlay): fading there dips
  continuous speech for no reason.
- **Reset timestamps on every trimmed segment:** apply `setpts=PTS-STARTPTS`
  and `asetpts=PTS-STARTPTS` whenever trimming inside a filtergraph or before
  concatenation so downstream A/V timing never drifts.
- **Pad ASR-driven speech cuts:** leave `~80–120 ms` of pre/post padding around
  Whisper word boundaries so plosives (`p`, `t`, `k`) and trailing consonants
  are never clipped. At a sentence break, place the edge by the audio, not the
  word time ([cut by transcript](#cut-by-transcript-without-clipping-syllables)).
- **Strict spec-match before `xfade`:** every clip entering `xfade` (and
  `acrossfade`) must share identical resolution, `pix_fmt`, fps and timebase
  (`fps=30,settb=AVTB` or matching `-video_track_timescale`). Pre-render static
  title or end cards into matching fixed-frame MP4s before passing them into
  `xfade`.
- **Tail-freeze when voiceover outruns video:** if narration finishes slightly
  after the final video frame, extend the last frame cleanly with
  `-vf "tpad=stop_mode=clone:stop_duration=<sec>"` instead of cutting to black
  or clipping the final syllable.
- **Burn subtitles last:** apply burned-in captions only after all trimming,
  scaling, reframing and transitions are locked so glyph edges stay sharp at
  final resolution and timestamps match the finished timeline.

## Jump cuts and silence removal

`silenceremove` acts on audio only and desyncs the picture. Cut both streams
from the same ranges instead.

1. Prefer word gaps from the Whisper JSON: keep each phrase from its first
   word start minus 80–120 ms to its last word end plus 80–120 ms. This also
   lets you drop fillers and false starts, which silence detection cannot see.
2. Or detect silence: `ffmpeg -i <in.mp4> -af silencedetect=noise=-35dB:d=0.4 -f null - 2> work/silence.log`
   and read `silence_start` and `silence_end`. Speech sits around -16 to -26 dB,
   so -30 to -40 dB is a sensible threshold (rule of thumb; tune per room). The
   filter defaults, -60 dB and 2 s, are too loose for editing.
3. Invert the silences to keep ranges, pad each by `~80–120 ms` so plosives and
   trailing consonants are not clipped, and drop ranges shorter than about
   0.3 s.

Small cuts via select (a few ranges):

```bash
ffmpeg -i <in.mp4> \
  -vf "select='between(t,0,4.2)+between(t,5.1,9.8)',setpts=N/FRAME_RATE/TB" \
  -af "aselect='between(t,0,4.2)+between(t,5.1,9.8)',asetpts=N/SR/TB" \
  -c:v libx264 -crf 18 -c:a aac work/jumpcut.mp4
```

For many ranges, use the EDL below. [auto-editor](https://github.com/WyattBlue/auto-editor)
(Unlicense) automates silence cuts if the user approves installing it. A
cut every second or two hides pauses but also removes natural breath; listen
to the result and restore a beat before a punchline or a number.

### Cut by transcript without clipping syllables

Word timestamps are good enough to find a phrase and not good enough to place
a cut at a sentence end. Whisper tends to give the pause after a sentence to
the last word, so that word's `end` can run late, up to about 0.75 s in the
measurements of the MakeMyClip editor (MIT; see SOURCES). A cut placed on it
removes the first syllable of the next sentence. How wrong the times are
depends on the recording and the model: on clean synthetic speech with
whisper.cpp `base` (2026-12-21) the sentence-final ends matched the measured
silence within 0.04 s, while the first three or four words after each pause
collapsed to zero length at the pause's end and the period arrived as its own
token carrying the tail. Either way the word times around a pause are the
least reliable ones in the file, so measure the pause instead of trusting them.

- **Place sentence-boundary edges in the real pause.** Measure RMS in 10 ms
  frames from about 0.9 s before the word boundary to 0.05 s after it and take
  the quiet run closest to the boundary. Starting thresholds: a frame is quiet
  when it sits near the clip's noise floor (about 10 dB above the 5th
  percentile and at least 20 dB under the 95th), a pause lasts at least 80 ms,
  and a burst of 40 ms or less inside it is ignored. Tune per recording.
  `astats` per window gives the levels with no extra package:
  `ffmpeg -ss <T-0.9> -t 0.95 -i <in.wav> -af "asetnsamples=480,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=work/pause.txt" -f null -`
  (480 samples is 10 ms at 48 kHz).
- **Flag ambiguity instead of guessing.** When two or more pauses of 0.12 s or
  longer are in reach, or none is, keep the transcript time, list the edge as
  unverified and put its timestamp on the ear-check list.
- **Only sentence breaks and restarts move.** Inside a sentence the edge
  follows the word times plus the usual padding.
- **Leave room tone, and leave a beat.** "Cut the pauses" means shorten them,
  not remove them: aim for about 0.2 to 0.3 s of pause between sentences in
  the result (roughly 0.1 s kept on each side of a cut), more before a
  punchline or a number. Keep the speaker's own pause before the removed words
  and about 0.1 s of room tone before the next ones. Keep at least 60 ms of
  audio on each kept side so the seam check below has something to measure.
- **Detect immediate retakes by rule, then confirm.** A retake is a phrase of
  2 to 12 words said twice in a row, compared after lowercasing and stripping
  punctuation, longest match first; cut the earlier take. A single repeated
  word ("very very", "no, no, no") is emphasis, not a retake, and stays. List
  the matches and their times for the user before cutting. Whisper often drops
  fillers such as "um", so a transcript search does not find them; use silence
  and ear for those.
- **Never cut by a stale word index.** A cut changes every later timestamp and
  index. Record which transcript (file, model, language, date) each cut list
  was built from, and re-transcribe the result before the next round of
  word-based cuts. Refuse a cut list built on an older transcript rather than
  applying it shifted.
- **Cut first, caption last.** Captions do not follow a later cut; see
  [captions](captions.md#cut-first-then-caption).

### Check every seam

A seam can pass the duration check and still clip a word. After each cutting
round, measure both sides of every hard cut and look at the picture jump:

```bash
# Peak in the 60 ms on each side of a seam at T seconds in the rough cut
ffmpeg -hide_banner -ss <T-0.06> -t 0.12 -i work/rough.mp4 -vn \
  -af astats=measure_overall=Peak_level:measure_perchannel=none -f null - 2>&1 | grep "Peak level"

# Last frame before and first frame after the seam, side by side.
# Start one frame early (T - 0.033 at 30 fps); the tile filter gathers two frames into one image.
ffmpeg -ss <T-1/fps> -i work/rough.mp4 -frames:v 1 -vf "scale=320:-2,tile=2x1" work/seam_<n>.jpg
```

A peak above about -30 dBFS means the cut runs through sound: usually a
clipped word, sometimes a click. It is a reason to move the edge and listen,
not a verdict; a cut inside steady room noise can read loud and be fine. Put
every flagged seam's timestamp in the ear-check list of the
[listening gate](audio.md#listening-gate), and read the frame pairs for a jump
that looks like a glitch rather than a cut. Seam times come from the running
sum of the **encoded segment durations** (`ffprobe` each `seg_*.mp4`), which
equals the EDL sum only when the cut times sit on frame boundaries
([EDL](#edl-csv-to-commands)). The threshold and the 60 ms window follow the same
MakeMyClip check.

### Optional tool: a transcript-indexed editor

For one job class, a **local talking-head, podcast or tutorial recording cut
down to a short** (pauses, retakes, word cuts, captions, a 9:16 version), the
[MakeMyClip editor](https://github.com/MakeMyClip/editor) (MIT) is the
preferred path when the user approves installing it. It applies the rules
above itself, refuses a word cut built on a stale transcript instead of
misplacing it, and makes every timeline edit undoable. Propose it like any
other install ([workspace](workspace.md#propose-installs-then-wait)) and say
all of this first:

- It needs Node 24 or later and a user-installed whisper.cpp with a model
  (`MAKEMYCLIP_WHISPER_MODEL`); it has no mlx-whisper path.
- The package downloads its own FFmpeg (`ffmpeg-static`) at install: a network
  step and a GPL or nonfree binary depending on the platform. Point it at the
  already-checked local build with `MAKEMYCLIP_FFMPEG_PATH` instead.
- It is pre-1.0 (0.7.7 on 2026-12-21). Pin the version; never run a floating
  `npx -y`. Its default workspace is the system temp folder: set
  `MAKEMYCLIP_WORKSPACE` to the project's `work/` folder.
- Its captions, titles and cards render with `drawtext`. The slim Homebrew
  FFmpeg has no `drawtext`, and the tool then refuses any export that contains
  text (`doctor` reports it up front). Cut with it and burn captions with the
  libass path in [captions](captions.md), or point it at a build that lists
  `drawtext`.
- `timeline new` creates a 1920x1080 canvas whatever the source is: pass
  `--width`/`--height` (or `reframe`) so a 720p or vertical source is not
  silently rescaled.
- Its upstream notes say it is not tuned for timelines over about 30 minutes
  or hundreds of clips, and its NLE export drops reframes, zooms, speed
  changes, color and split edits.

```bash
export MAKEMYCLIP_WORKSPACE="$PWD/work/makemyclip" MAKEMYCLIP_FFMPEG_PATH="$(command -v ffmpeg)"
export MAKEMYCLIP_WHISPER_MODEL=<path/to/ggml-model.bin>
export npm_config_ignore_scripts=true      # skips the bundled FFmpeg download; the local build is used
clip() { npx @makemyclip/editor@0.7.7 "$@"; }
clip doctor                                                # setup report; read the warnings
clip timeline new --width <W> --height <H>
clip timeline add-media work/<clip>_cfr.mp4                # a working copy, never raw/
clip timeline transcribe --sentences                       # sentence list with word indices and the transcript id
clip timeline remove-retakes <clipId> --dry-run            # then without --dry-run
clip timeline silence <clipId> --dry-run                   # per clip; cuts create new clip ids (timeline show)
clip timeline cut-words <clipId> <from> <to> --transcript <transcriptId>
clip timeline check --sheet work/seams.jpg                 # peak on both sides of each cut, and frame pairs
clip timeline reframe 9:16 --fit cover && clip timeline loudness -14
clip timeline export work/rough.mp4                        # or <name>.xml (FCP7 XML) / <name>.fcpxml
clip timeline undo                                         # every timeline edit is reversible
```

This sequence was run here on 2026-12-21 (0.7.7, Node 26, FFmpeg 9.1, whisper.cpp
`base`) on a synthetic talking clip with known pauses and one repeated
sentence. It removed the earlier take and left "very, very" alone, kept about
0.09 s after each phrase, exported a cut whose re-transcription had every
sentence intact, wrote both XML formats, and measured -14.0 LUFS after the
loudness step. Two things behaved differently from a first reading: `--transcript`
refuses a cut only when the clip was transcribed again, so a word cut still
applies after other cuts and the dry run is the real safeguard; and `undo`
reverts whatever edit was last, so read `timeline log` before using it. Run
`--help` first on any other version. The approval gates of this
skill still apply on top: `raw/` stays read-only (ingest a working copy), a
low-resolution preview before any final export, nothing published. Keep the
FFmpeg path in this file for everything else: HDR or variable-frame-rate
sources (normalize first, then either path), long or multi-source timelines,
mixed-source transitions, music ducking, two-speaker layouts and anything with
motion graphics, and as the fallback when the tool is not approved or misbehaves.

### Presenter rough-cut heuristics

When assembling a single-camera talking head from raw takes:

- **Multi-take curation manifest (`work/takes_packed.md`):** before assembling
  the rough cut, log repeated takes side by side (line/beat, clip + timecode,
  delivery note, `pick`/`drop` reason) so the selection is auditable and easy
  to swap without re-hunting raw clips.
- **Last complete retake wins:** when a speaker restarts or stumbles mid-thought,
  drop the false starts and keep the final clean delivery. The
  [immediate-repeat rule](#cut-by-transcript-without-clipping-syllables) finds
  the back-to-back ones; retakes separated by other speech still need the
  manifest above.
- **Alternating punch-in zoom (`100% / 110%`):** alternate a subtle crop/scale
  bump across consecutive jump cuts (`scale=iw*1.1:ih*1.1,crop=iw/1.1:ih/1.1`)
  so single-camera cuts look intentional rather than glitchy.
- **Cut on energy troughs:** place every cut point inside a low-energy silence
  trough, never mid-word or mid-plosive.
- **Post-cut duplicate-phrase check:** re-transcribe the rough cut and flag any
  phrase repeated within a 10-second window to catch missed retakes before
  locking the timeline.

## EDL CSV to commands

Keep the cut list in a file the user can read and edit. One row per kept
range; no commas inside fields. Run from the project folder, so `raw/` is `../../raw/`.

```csv
id,source,in,out,note
01,../../raw/<clip-a>.mp4,00:12.400,00:15.100,hook
02,../../raw/<clip-a>.mp4,00:31.000,00:36.800,problem
```

```bash
: > work/list.txt
while IFS=, read -r id src tin tout note; do
  [ "$id" = id ] && continue
  ffmpeg -y -ss "$tin" -to "$tout" -i "$src" -c:v libx264 -crf 18 -preset medium -r 30 -pix_fmt yuv420p \
    -c:a aac -ar 48000 -b:a 192k "work/seg_$id.mp4"
  echo "file 'seg_$id.mp4'" >> work/list.txt
done < work/edl.csv
ffmpeg -y -f concat -safe 0 -i work/list.txt -c copy work/rough.mp4
```

**Snap every `in` and `out` to a frame boundary** before running the loop
(`round(t * fps) / fps`, so multiples of 0.0333 s at 30 fps), and clamp the
last `out` to the source duration. Video can only end on a frame, so an
unsnapped cut makes each segment's picture up to one frame longer than its
sound; the join then pads the gap and the error adds up. Measured here on six
segments: 10 to 60 ms of mismatch per segment and 0.2 s of total drift
against the EDL unsnapped, and identical picture and sound durations per
segment once snapped. After the join, compare the two stream durations
(`ffprobe -show_entries stream=codec_type,duration`): they should agree within
about a frame, and with the EDL sum. In a flat project folder the `source` column is
`raw/<clip>.mp4`, not `../../raw/`.

Every segment shares codec, size, rate and sample rate, so the join needs no
re-encode. Reset timestamps (`setpts=PTS-STARTPTS`, `asetpts=PTS-STARTPTS`)
when filtering segments and apply `~30 ms` audio fades at each seam
(`-af afade=t=in:d=0.03,afade=t=out:st=<dur-0.03>:d=0.03`) so hard cuts never
click. Map EDL rows to storyboard scenes by id so a revision touches one row.
The EDL-file idea follows the layered pipeline in `affaan-m/ecc` (MIT; see
SOURCES).

### NLE interchange (.otio and FCPXML)

When handing a rough cut off to DaVinci Resolve, Premiere Pro or Final Cut Pro
for manual grading, sound finish or client tweaks, export a non-destructive
timeline instead of baking irreversible cuts:

- **OpenTimelineIO (`.otio`):** build a timeline from `work/edl.csv` with the
  `opentimelineio` Python library (propose installing it first per
  [workspace](workspace.md#propose-installs-then-wait)). Resolve and Premiere
  import `.otio` natively or via adapters while preserving original media links,
  handles and separate audio tracks.
- **FCPXML:** generate standard FCPXML directly from `work/edl.csv` with zero
  extra dependencies, referencing `raw/` clips and exact source timecodes for
  Final Cut Pro and DaVinci Resolve.

- **Pick the format by the destination (reported behavior; re-test on the
  user's version):** Premiere Pro does not import FCPXML, so give it FCP7 XML
  (`xmeml`) or `.otio`. For DaVinci Resolve, the MakeMyClip project reports
  (one tester, Resolve 21.2.1, December 2026) that FCPXML import can misplace
  titles and turn colored cards black, and that `xmeml` round-trips cleaner.
  Final Cut Pro takes FCPXML.
- **Say what does not survive.** A cut list carries clips, in/out points and
  order. Speed changes, color, keys, reframes and zooms, rotation, wipes and
  J/L split edits generally do not cross; list the ones the edit uses in the
  handoff so the editor rebuilds them on purpose.
- **Captions travel as a sidecar.** Write the `.srt` beside the timeline file
  and import it as a subtitle track by timecode; do not rely on titles inside
  the XML.
- **Media stays put.** Interchange files reference source paths; moving or
  renaming `raw/` after export breaks the relink.

Check: the rough cut's duration matches the sum of the EDL, speech starts and
ends on the right words, every seam was measured and the flagged ones were
listened to, and no audio click or clipped syllable remains at a seam.

### Split edits and speed ramps

- **J-cuts and L-cuts go last.** In a J-cut the next clip's sound starts under
  the outgoing picture; in an L-cut the outgoing sound runs under the next
  picture. Move only the picture cut and leave the sound cut where it was:
  place a J-cut's picture cut at the first pause in the incoming speech and an
  L-cut's just before the outgoing clip's last phrase, about 0.5 s when no
  transcript exists, and leave each clip at least 1 s of its own picture. Do
  them after all cuts and trims, because a later cut through a split edit can
  leave a clip with sound and no picture.
- **A speed ramp is a time map, and captions must follow it.** A constant
  `setpts` change is in [trim and join](#trim-and-join). For a ramp, treat the
  move as a curve from output time to source time: its slope is the speed and
  a flat stretch is a freeze. Any word timestamp taken from the source has to
  pass through the same curve before it places a caption or a sound cue, or
  captions drift on every ramped shot. Never ramp a shot where someone is
  speaking on camera unless the sound is replaced.

## Field shooting and semantic B-roll

When guiding a shoot or organizing incoming B-roll for a talking-head hybrid:

### Three-capture field shooting rule

- **Three angles per moment:** capture every key action **close**, **medium**,
  and **wide (0.5x)** in 2–3 s steady clips so the edit always has cut-on-action
  coverage without jump-cut fatigue.
- **Motion discipline:** hold the phone completely static when the subject is
  moving; add a slow push-in or lateral slide only when the subject is still.
- **Presenter through-lines:** capture at least **5 through-line shots** of the
  presenter (entering, working, reacting, glancing up) to anchor transitions
  and open/close beats.

### Semantic B-roll pipeline

1. **Role tagging:** classify every candidate clip by visual role
   (`talking-head`, `product-ui`, `b-roll-action`, `establishing`, `cutaway`)
   alongside duration and framing.
2. **Labeled contact sheet:** render a thumbnail sheet with clip ID and role
   burned onto each tile (`fps=1/2`, `drawtext`, `tile`) so the user picks
   B-roll visually rather than guessing filenames.
3. **Ban memory (`work/broll_bans.json`):** keep a project-local JSON log of
   rejected clips (with reason) and already-placed clip/timecode ranges so
   subsequent B-roll passes never recycle a vetoed or previously used shot.

## Reframe 16:9 to 9:16

Choose by content, not by habit.

| Source | Method | Why |
| --- | --- | --- |
| Talking head, subject near center | Crop | Fills the frame; keeps resolution if the source is 4K or at least 1080p |
| Subject off-center or moving | Crop with an x offset per scene | `crop=ih*9/16:ih:<X>:0`; change X at cuts, not mid-shot |
| Wide scene, context matters | Blurred pad, last resort | Whole frame stays visible but uses little of the screen |
| Screen recording, dashboard, wide UI | Redesign | A cropped desktop loses context and its text is unreadable on a phone |

```bash
# Center crop to 1080x1920
ffmpeg -i <in.mp4> -vf "crop=ih*9/16:ih,scale=1080:1920:flags=lanczos,setsar=1" -c:a copy work/vert_crop.mp4

# Blurred pad: sharp original in the middle, blurred copy behind
ffmpeg -i <in.mp4> -filter_complex \
 "[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1" \
 -c:a copy work/vert_pad.mp4
```

Redesign for screen recordings: compose a vertical layout in HyperFrames, such
as the UI zoomed to the active region in the upper band, a headline or
caption below it, and a split for before and after. One timeline, several
aspect templates: do not edit each aspect separately. Record mobile UI at 9:16
natively when the product has a mobile app. Details and safe areas:
[demo](demo.md) and [social](social.md#safe-zones).

Before cropping a talking head into a band or a split layout, scan the
**whole clip**, not one frame: recorders and call apps shift the framing or
add letterbox bars part-way, and a crop tuned on frame 0 then shows a black
strip later.

```bash
# Detected picture area twice a second; more than one distinct value means the framing changes
ffmpeg -hide_banner -i <in.mp4> -vf "fps=2,cropdetect=limit=24:round=2:reset=1" -an -f null - 2>&1 \
  | grep -o "crop=[0-9:]*" | sort | uniq -c
```

Crop inside the smallest area the scan reports (raise the crop top rather than
lower it), and treat a run of near-black frames at the head or tail (a logo
slate, a "recording started" card) as "no speaker" so a picture-in-picture or
band never shows black there; `blackdetect` in
[verify the file](#verify-the-file) finds those runs. Idea adapted from
`open-edits` (MIT; see SOURCES).

A 1080p source cropped to 9:16 has only 608 px of width; scaling it to 1080
softens the image. Shoot or screen-record with a vertical delivery in mind
when possible.

### Active-speaker reframing and 2-speaker podcasts

- **Smoothed active-speaker tracking:** when tracking a moving speaker across a
  16:9 frame (using per-shot keyframes, or a local face/speaker tracker if the
  user approves installing one), apply a **deadband** (ignore small head drifts
  within ~4–8% of frame width) and clamp **max pan velocity** on the crop X
  coordinate. Never feed raw per-frame face boxes straight into `crop`: it
  produces seasick jitter. For static presenters, switch X only at cuts.
- **2-speaker podcasts in 9:16:** choose the mode that fits the conversation:
  - **Stacked split-screen** for rapid banter, interruptions and visible
    reactions — crop each speaker to a 9:8 box, scale to `1080x960` and stack
    with `vstack` (from a single 16:9 2-shot; for separate camera angles, crop
    each input directly to `1080x960`):
    ```bash
    ffmpeg -i <wide_2shot.mp4> -filter_complex \
      "[0:v]crop=iw/2:iw*4/9:0:(ih-iw*4/9)/2,scale=1080:960:flags=lanczos[top];\
       [0:v]crop=iw/2:iw*4/9:iw/2:(ih-iw*4/9)/2,scale=1080:960:flags=lanczos[bot];\
       [top][bot]vstack=inputs=2,setsar=1[v]" -map "[v]" -map 0:a -c:a copy work/podcast_split.mp4
    ```
  - **Speaker-cut mode** for clean storytelling and longer answers — full-frame
    `1080x1920` crop switching to the active speaker with a minimum hold of
    `~1.5–2 s` so quick backchannels ("yeah", "right") do not trigger rapid
    ping-pong cuts.

## Low-resolution preview

The user approves the rough cut at preview quality before any final encode.

```bash
ffmpeg -i work/rough.mp4 -vf scale=540:960 -c:v libx264 -crf 30 -preset veryfast -r 30 -pix_fmt yuv420p \
  -c:a aac -b:a 96k work/preview_rough.mp4
```

Show the preview with a short change list (cuts, order, reframe), then wait.
Previews of the later phases follow the same rule: low-res, quick, and
rebuilt after every change. Never replace an approved preview silently.

## Export presets

Final encode only after the user approves the finished preview. Write to
`exports/`.

```bash
# Social master 1080x1920 for Reels, TikTok, Shorts
ffmpeg -i <final-mix.mov> -c:v libx264 -profile:v high -level:v 4.1 -pix_fmt yuv420p -preset slow -crf 18 -r 30 \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart exports/<slug>_1080x1920.mp4
```

Constant frame rate (`-r 30`), 4:2:0 8-bit, explicit BT.709 color tags and
`+faststart` (moov atom at the front) are what keep playback, Apple/QuickTime
color rendering and upload processing predictable. A different crf
trades size for quality; 18 is a quality-first default for a master that the
platforms re-encode anyway. Platform limits (length, file size, resolution,
bitrate) change: take them from [social](social.md) and re-verify at the
platform's own help pages before the final render.

Landing-page loops and embedded players use different codecs, no audio,
posters and size budgets; hand those to [web](web.md). Feed variants (4:5,
1:1) use the same timeline with a different crop or layout.

### Messaging / WhatsApp preset (`< 10 MB`)

Use this 2-pass size-capped preset when sharing previews or ad cuts over
WhatsApp, Slack or Telegram. Scale the minor edge to `720p`, apply light
denoising (`hqdn3d=1.5:1.5:4:4`) so film grain does not blow up the bitrate,
and budget video bitrate for `~9.5 MB` total with `96k` AAC audio:
`video_kbps = floor((9.5 * 8192 / duration_s) - 96)`.

```bash
# Replace <DUR_S> with ffprobe duration in seconds and <V_KBPS> with (9.5 * 8192 / DUR_S) - 96
VF="scale='if(gt(iw,ih),-2,720)':'if(gt(iw,ih),720,-2)',hqdn3d=1.5:1.5:4:4,format=yuv420p"
ffmpeg -y -i <final-mix.mp4> -vf "$VF" -c:v libx264 -b:v <V_KBPS>k -pass 1 \
  -passlogfile work/wa2pass -an -f null /dev/null
ffmpeg -y -i <final-mix.mp4> -vf "$VF" -c:v libx264 -b:v <V_KBPS>k -pass 2 \
  -passlogfile work/wa2pass -c:a aac -b:a 96k -ar 48000 -movflags +faststart \
  exports/<slug>_msg_720p.mp4
```

## Verify the file

```bash
ffprobe -v error -show_entries stream=codec_name,profile,pix_fmt,color_space,color_primaries,color_transfer,color_range,width,height,r_frame_rate,avg_frame_rate,sample_rate,channels:format=duration,size -of json exports/<file>.mp4

# moov before mdat means faststart worked
ffmpeg -v trace -i exports/<file>.mp4 2>&1 | grep -m2 -E "type:'(moov|mdat)'"

# Tier 1 deterministic defect scans: full decode, dead black frames and freezes
ffmpeg -v error -i exports/<file>.mp4 -c:v rawvideo -f null -
ffmpeg -i exports/<file>.mp4 -vf "blackdetect=d=0.1:pix_th=0.10,freezedetect=n=-60dB:d=2" -an -f null - 2>&1 | grep -E "black_|freeze_"

# Frame 0 and a mid frame, to look at
ffmpeg -i exports/<file>.mp4 -frames:v 1 work/check_first.png
ffmpeg -ss 00:00:05 -i exports/<file>.mp4 -frames:v 1 work/check_mid.png

# Per frame: change from the previous frame (YDIF, mean absolute luma difference, 0-255) and luma range
ffmpeg -v error -i exports/<file>.mp4 -vf \
  "scale=96:-2:flags=area,format=yuv420p,signalstats,metadata=print:key=lavfi.signalstats.YDIF:file=work/framediff.txt,metadata=print:key=lavfi.signalstats.YMIN:file=work/ymin.txt,metadata=print:key=lavfi.signalstats.YMAX:file=work/ymax.txt" \
  -an -f null -
```

Read the two logs for three defects that `blackdetect` and `freezedetect` miss
(checks adapted from `motion-graphics-skills`, MIT; see SOURCES; the pattern
and thresholds below were re-derived and tried here on synthetic clips, so
treat the numbers as starting points and confirm every hit on extracted
frames). The helper runs the same scan and fails on the first two:
`python3 -I scripts/analyze_video.py qa <file> --out work/qa`. Two traps when
reading the logs by hand. Entry `n` of `framediff.txt` is the change **into**
frame `n` (entry 0 is always 0), so a stray frame `n` shows at entries `n` and
`n + 1`. And near-zero values print in scientific notation
(`YDIF=6.12745e-05`): parse them as floats, because a pattern that stops at
the `e` reads 6.1 and reports a pop on a frozen frame, which happened here.

- **One-frame pop:** a hard cut is one spike in `framediff.txt`; a stray flash
  frame is **two adjacent spikes** (into the wrong frame and out of it) with
  ordinary values on both sides. Flag two neighbors above about 4 whose
  surrounding frames are under about a third of the smaller spike. A pop that
  lands exactly on a planned scene change is still a pop: a cut has one spike.
- **Flat-frame gap:** two or more consecutive frames where `YMAX - YMIN` is
  under about 16 are a uniform colour: a hole between scene windows, a missing
  layer or an unrendered canvas. Ignore the first and last second and any
  deliberate solid card in the storyboard.
- **Still opening:** when the storyboard says frame 0 moves, the differences
  inside the first 1.5 s should not sit at the noise floor for more than about
  0.5 s. With the area-averaged 96 px copy above, a frozen frame under light
  film grain read 0.01 to 0.04 here and ordinary motion about 1.7, so 0.1 is a
  workable "did not change" line; under heavy grain or with a different
  scaler the floor rises, so measure it on a deliberate hold in the same file
  before trusting the line.

When grabbing a still near the end, clamp the time to the last video frame: if
the audio outlasts the picture, a grab in the tail can write nothing and
report success.

Expect h264 High, `yuv420p`, the storyboard's frame size (1080x1920 for the
social master), `r_frame_rate` equal to
`avg_frame_rate`, aac at 48000 Hz with the source's channel count (a 16 kHz
mono track means the Whisper scratch file was muxed; see
[audio](audio.md#attach-to-the-picture)), zero full-stream decode errors, no
unintended `blackdetect` or `freezedetect` hits (tune `freezedetect` duration
when deliberate static holds exist), and duration drift within `< 0.6 s` of the
planned storyboard runtime (and within a frame of the approved preview). Check
loudness with the commands in [audio](audio.md), or run the optional local
helper [`analyze_video.py`](../scripts/analyze_video.py) (`qa` mode). Open the
first frame (it is the hook and the thumbnail), and watch the whole file once
on a phone-sized window. The full 3-tier QA and pre-publish list is
[publish-checklist](publish-checklist.md); the agent never publishes.

Check: the probe matches the preset, frame 0 is the hook, and the export is
named, versioned and placed in `exports/`.

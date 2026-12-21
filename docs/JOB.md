# Job file guide for Codex

The employee supplies the spoken material and script. Codex plans the cut and writes an ignored job.json. The engine requires this plan. It does not infer a story from file names. Run from the repository root.

```powershell
.\.venv\Scripts\python.exe engine/reel.py scan --lang mr
.\.venv\Scripts\python.exe engine/reel.py preview --job job.json
```

Scan returns .cache/analysis.json with each file's name, content hash, duration, audio availability and Word/second timings. Each words row is [start seconds, end seconds, token, confidence]. Whisper is approximate. Read the approved script and listen to doubtful words locally before timing them. For a second edit use job-revision.json, which remains private.

## Example structure

These are fictional values. Replace them with real approved content, matching filenames and timings. Remove optional fields for absent assets. Only use the current job's media.

```json
{
  "language": "mr",
  "script": "आज आपण भेटूया. ही आपली शाळा.",
  "shots": [
    {
      "clip": "take one.mov",
      "range": [0.5, 3.5],
      "cues": [[0.1, "आज आपण|भेटूया.", [0.1, 0.6, 1.2]]],
      "zoom": [1.04, 1.12],
      "visuals": [{"kind":"prop","file":"generated/demo/book.png","side":"left","from":0.15,"to":2.65,"width":360}]
    },
    {
      "clip": "next.mp4",
      "range": [1, 4],
      "cues": [[0.12, "ही आपली|शाळा."]],
      "visuals": [{"kind":"panel","file":"campus.jpg","from":0,"to":2.7}]
    }
  ],
  "logos": {"left":"left.png","right":"right.png"},
  "outro":"end.mp4",
  "music":true,
  "quiet":[3.5,5.6],
  "sfx":[["Clean whoosh.mp4",3.02,0.53,-26]]
}
```

- language is mr, hi or en. script is a literal match for the joined captions after line breaks and whitespace are normalised. Keep each caption short, no trailing spaces and one space between words. Separate the white and yellow lines with |. A single line is accented. The last caption continues to the cut. Do not put instructions in the script.
- range is [source in, source out] in seconds. Each shot needs audio and at least 0.3 seconds. Repeat the same clip in separate shots to remove a bad take or pause. Each cue is [shot-relative onset, copy, optional shot-relative word onsets]. If supplied, include one onset per word including the first. Timings must increase within the shot. Split long lines before they become too small. The first two cue fields alone use detected onsets when counts agree, otherwise estimated timing. Inspect accuracy.
- Scan metadata is measured before rotation. FFmpeg rotates automatically. Use cropX from 0 to 1 for off-centre horizontal crops, zoom as two factors from 1 to 1.45, captionY in screen pixels, gamma and saturation as positive factors, ev for HDR source exposure. One foreground speaker per shot gives the best results. Frame numbers are zero-based at 30 fps.
- All visual and logo paths are relative to asset/. Use prop for true transparent 8-bit RGBA PNGs and panel for RGB images. Use distinct visual periods of at least 1.2 seconds. Allow space for logos. Use only one panel at a time. Keep alpha edges clean. The optional outro is fitted without added overlays. If no client files are provided, omit logos and outro. Never use the reference client's marks.
- Each SFX entry is [filename inside SFX, seconds from programme start, length in seconds, gain in dB]. Keep gains between −60 and −10 dB. Use sparse cues. Music defaults to a generated instrumental. Set music false for voice only, tempo and musicDb for the instrumental, quiet for the softer global time interval. Review music, clipped syllables and logo clearance at normal playback speed.
- style accepts accent and text CSS colours, sizes [80,98], faces [0,1] for Poppins Regular and SemiBold, 2 for Bold, extraFonts as approved TTF or OTF file names in asset/ beginning at index 3, reveal as word or phrase, gradient and depth from 0 to 1, logoTop, logoWidth, inset and captions true/false. A requested change applies to this job only. No copy of the shared engine should be modified for routine changes.
- The review stays local, including raw inputs, working audio, timeline, speech cache, generated images, output and job files. Each successful run creates output/<version>/preview.mp4, captions.srt, frames.jpg, eyes.json, checks.json and working files. Expect additional space for intermediate video. The engine is not a delivery or upload command.

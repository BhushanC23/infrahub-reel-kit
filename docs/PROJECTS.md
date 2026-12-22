# Project commands for Codex

Run these commands in PowerShell from the folder containing Setup.cmd. Replace the example ID with the exact value returned by new or list. Each command chooses its own project. Run one render per laptop at a time on modest hardware.

## Set up a reusable client

```powershell
$py = '.\.venv\Scripts\python.exe'
& $py engine/projects.py client "North Studio" --lang mr
```

Use the printed folder under `.local/Clients`. Add approved files there and update the existing client.json before creating a reel. Running client again opens the existing profile without rewriting it. Example with one supplied logo and an outro

```json
{
  "client": "North-Studio",
  "language": "mr",
  "logos": {"left": "Logos/mark.png"},
  "outro": "Outro/end.mp4",
  "direction": "Keep the opening calm. Leave a clean hold before the end card.",
  "style": {"accent": "#F5CE53"}
}
```

Remove unavailable entries. Use transparent PNG marks. Store right and left separately. Direction is guidance for Codex. The engine applies language, logos, outro and style. For a custom font, copy its approved file from Branding/Fonts to the root of 03-Assets and specify its basename in style.extraFonts. Keep client names consistent including case. Client and topic names allow up to 40 characters each. Spaces become hyphens.

## Create or resume

```powershell
& $py engine/projects.py new North-Studio "Summer Care" --lang mr
& $py engine/projects.py list
& $py engine/projects.py show North-Studio/001-Summer-Care
```

Use new only once per video. Use --unbranded to skip the snapshot. The default for a new client is mr. Choose hi for Hindi or en for English. Client settings are copied once into the project. To apply changed branding to an existing reel, save new files under new names in 03-Assets and reference them explicitly in a new job.

## Scan and preview

Put original takes directly in 01-Clips. Save only approved words in 02-Script/Approved-Script.txt as UTF-8. If the script was supplied in chat, Codex writes that file. Preserve a copy of a previous approved script before any authorized change. Read the matching analysis and prepare a job using [JOB.md](JOB.md).

```powershell
& $py engine/reel.py scan --project North-Studio/001-Summer-Care
& $py engine/reel.py preview --project North-Studio/001-Summer-Care --job edit-01.json
```

All paths below are relative to `.local/Projects/North-Studio/001-Summer-Care/`.

| Original kit convention | Project mode |
| --- | --- |
| clips/ | 01-Clips/ |
| asset/ | 03-Assets/ |
| asset/generated/ | 03-Assets/Generated-Images/ |
| .cache/analysis.json | .internal/cache/analysis.json |
| job.json | .internal/jobs/edit-01.json |
| output/ | 04-Previews/V01/ and later versions |

The job must include `"project": "North-Studio/001-Summer-Care"`. The script must match the approved file after whitespace normalization. All job asset paths start inside 03-Assets, including Branding/Logos. Use a job filename only with --job. Use unique new filenames for new plans. A job overrides the snapshot. Explicit `"logos": {}` and `"outro": null` suppress inherited branding. The presenter preset is the project default. Never point to another reel. SFX, models, references and Poppins remain shared.

## Revise a specific cut

```powershell
& $py engine/projects.py revise North-Studio/001-Summer-Care V01 edit-02.json
# Codex now changes only edit-02.json and records the feedback.
& $py engine/reel.py preview --project North-Studio/001-Summer-Care --job edit-02.json
```

The revision copies the resolved job and checks original clip and artwork fingerprints. Keep source assets immutable. A changed original must be restored before using that revision path. A new approved take or graphic needs a distinct name. Keep the prior job and its full preview folder. Missing files, invalid branding or an incomplete version require attention. Failed previews may reserve a number. Choose a completed cut. The history lives under 06-Review. Version numbers belong to each reel.

Older root-level jobs still work with the original commands in JOB.md. Use those commands only for explicitly selected legacy work. Never move existing employee files automatically.

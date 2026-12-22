<div align="center">

# InfraHub Reel Kit

**From camera takes to a review-ready vertical reel**

Windows x64 &nbsp; / &nbsp; 1080 × 1920 &nbsp; / &nbsp; 30 fps &nbsp; / &nbsp; Marathi · Hindi · English

[Setup](#setup) &nbsp; · &nbsp; [First prompt](#first-prompt) &nbsp; · &nbsp; [Frame gallery](#frame-gallery) &nbsp; · &nbsp; [Review](#review) &nbsp; · &nbsp; [Team updates](#team-updates)

</div>

[![Four frames from the health reel showing a title behind the presenter, a crowd scene, a bottle cutout and a rest scene](docs/frames/health.jpg)](docs/frames/health.jpg)

**01 / Health awareness** &nbsp; · &nbsp; Opening title → crowd context → object reveal → upper scene

These frames come from the V6 review cut. Click either strip for a closer look. Use the examples to judge timing, readability and depth. Choose fresh visuals for each script.

## Setup

**Once per laptop** · Sign in to GitHub with access to the private team repo. Install Git for Windows and open PowerShell in a short, writable path.

```powershell
git clone https://github.com/BhushanC23/infrahub-reel-kit.git
cd infrahub-reel-kit
.\Setup.cmd
```

Prefer GitHub Desktop? Choose **File → Clone repository**, open the cloned folder and double-click **Setup.cmd**. Keep the internet connected for the first install. The clone includes the sound library and reference videos.

1. Allow time for Python, Node, FFmpeg, packages and model downloads. Review any Windows or licence prompts. See [setup details](docs/TEAM.md).
2. Wait for **READY** before editing. If setup stops, share the last error with Codex, fix it and rerun Setup.
3. Open the folder containing this README in Codex. If the skill is missing, reopen the folder and ask Codex to read [SKILL.md](.agents/skills/infrahub-reel/SKILL.md) directly.

> **New laptop test** · Start with one short speaking clip and its approved script. Check voice sync, caption spelling, mask edges and playback on the laptop and a phone before starting a long job.

## Start a reel

| Folder | What goes here |
| :--- | :--- |
| [clips/](clips/) | **Required.** Current speaking takes in MOV, MP4, M4V, MKV or WebM. |
| [asset/](asset/) | Optional approved logos, photos, fonts, PNGs or outro. Leave empty for unbranded work. |
| [SFX/](SFX/) | Shared library of 483 sounds. Choose cues that support the voice and movement. |
| [references/](references/) | Team benchmarks for quality checks. Keep their footage and branding out of new edits. |

Back up previous inputs outside the working folder. Use separate clones for simultaneous clients. Keep originals, scripts, generated artwork and exports private.

## First prompt

Copy into Codex and replace the brackets. No job file to write by hand.

```text
$infrahub-reel
Project: [name]
Language: [Marathi / Hindi / English]
Approved script: [paste here or send in the next message]
Branding: [left logo, right logo, outro or none]
Creative notes: [target duration, audience, key moments or leave blank]

Setup verify karo aur approved script milne tak wait karo. Saare clips dekh aur
sun kar best takes select karo. Missing lines flag karo. Claims invent mat karo.
Presenter preset se complete 9:16 Full HD preview aur smooth playback copy banao.
Puri script samajhkar har main point ke liye visual plan karo. Jahan useful ho,
built-in image generation se realistic transparent PNGs ya scene images banao.
Client logos aur photos supplied assets se lo. Client files upload mat karo.
Voice clear rakho, movement ke saath SFX sync karo aur benchmark se compare karo.
Preview, captions, checks aur review notes ke links do. Paid services use mat karo.
Final export ke liye approval ka wait karo.
```

Image generation depends on account access and quota. If unavailable, use approved artwork or clean presenter shots and list missing visuals for review.

## Frame gallery

[![Four frames from the Godavari reel showing a layered title, a life ring, an upper warning panel and a bandage cutout](docs/frames/river.jpg)](docs/frames/river.jpg)

**02 / River awareness** &nbsp; · &nbsp; Layered title → safety cue → warning panel → detail shot

| Edit decision | What to check in motion |
| :--- | :--- |
| Opening | Fast, eased zoom-out. Sync Camera Charge to the move and protect the first word. |
| Depth | Reveal relevant PNGs from behind the presenter. Check hair and hands for flutter. Let rotation settle into a small swing. |
| Layout | Slide the presenter down for detailed upper scenes. Keep eyes and gestures clear. Use a subtle lower gradient and unboxed captions. |
| Type and brand | Check Marathi shaping against the script. Keep corner logos small, clear of app controls and off the outro. |
| Sound | Match cue levels across cuts. Listen for audible accents, clear dialogue and clean tails on phone speakers. |

[Benchmark video](references/benchmark.mp4) · [Creative direction](.agents/skills/infrahub-reel/references/direction.md) · [Editing playbook](docs/PLAYBOOK.md)

## Review

Open the latest successful version under **output/**. Start with **smooth.mp4** for playback and **preview.mp4** for Full HD detail.

| Files | Purpose |
| --- | --- |
| `captions.srt` | Check wording and timing against the approved script. |
| `job.json` and `timeline.json` | Inspect the project settings and edit decisions. |
| `checks.json` | Review technical results alongside a full watch-through. |

Ask for changes with a timestamp. For example, **“00:08 par zoom kam karo, keyword ko brand green karo aur SFX thoda soft rakho. New version banao.”** Keep earlier versions and shared defaults intact. Final delivery needs separate approval.

## Team updates

After the owner announces an update, finish the current preview, run **Update.cmd** in the clone, wait for **READY** and reopen Codex. ZIP downloads cannot pull updates.

[Owner and employee guide](docs/TEAM.md) · [Job format](docs/JOB.md) · [Test history](docs/TESTED.md) · [Skill changes](docs/SKILL_IMPROVEMENTS_V3.md)

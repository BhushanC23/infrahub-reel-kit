<div align="center">

# InfraHub Reel Kit

**From camera takes to a review-ready vertical reel**

Windows x64 &nbsp; / &nbsp; 1080 × 1920 &nbsp; / &nbsp; 30 fps &nbsp; / &nbsp; Marathi · Hindi · English

[Onboarding](#employee-onboarding) &nbsp; · &nbsp; [Manual setup](#setup) &nbsp; · &nbsp; [First prompt](#first-prompt) &nbsp; · &nbsp; [Frame gallery](#frame-gallery) &nbsp; · &nbsp; [Review](#review) &nbsp; · &nbsp; [Team updates](#team-updates)

</div>

[![Four frames from the health reel showing a title behind the presenter, a crowd scene, a bottle cutout and a rest scene](docs/frames/health.jpg)](docs/frames/health.jpg)

**01 / Health awareness** &nbsp; · &nbsp; Opening title → crowd context → object reveal → upper scene

These frames come from the V6 review cut. Click either strip for a closer look. Use the examples to judge timing, readability and depth. Choose fresh visuals for each script.

## Employee onboarding

**New laptop? Start here.** Sign in to GitHub with access to the private repository. Open a writable workspace in Codex, copy the entire prompt below and approve any required sign-in or installation requests. Keep the internet connected. If you already have a verified installation, skip to [Start a reel](#start-a-reel).

```text
Set up InfraHub Reel Kit for video editing on this Windows laptop.
Private repository: https://github.com/BhushanC23/infrahub-reel-kit.git
Preferred folder: C:\InfraHub\InfraHub-Reel-Kit

Use English for all instructions, progress updates, documentation, errors
and reports. Preserve the original language of scripts and video content.

1. Inspect the computer
Check Windows version, architecture, CPU, GPU, RAM and free space.
Check Git, GitHub access and installed tools. Install missing prerequisites
where authorised. Use interactive sign-in if needed. Never request credentials
in chat. Flag compatibility issues and use a writable path if needed.

2. Clone and inspect
Clone the complete repository with Git. If a clone already exists, check
its origin, branch, revision and local changes before using it. Preserve
existing work. Never reset, force, overwrite or delete employee files.
Read README.md, AGENTS.md, .agents/skills/infrahub-reel/SKILL.md, the
creative direction guide, setup scripts, configuration and relevant docs.
Follow the setup instructions once. Do not restart this prompt recursively.

3. Install and verify dependencies
Run Setup.cmd from the clone root. Follow repository versions and locks.
Check Python 3.12 x64, the isolated environment, Node.js, npm, browser,
FFmpeg, FFprobe, Whisper, recurrent matting, face detection, model files,
audio and video packages, motion tools and fonts for Marathi, Hindi and
English. Keep CPU support and use acceleration only if supported.
Resolve setup problems within scope, rerun checks and preserve security
settings, model checksums and shared creative defaults.

4. Check the skill and library
Verify that Codex can find and read the infrahub-reel skill. If discovery
fails, report it and explain how to open the clone root and load SKILL.md.
Review the references and SFX inventory. Understand take selection,
framing, eye alignment, grading, eased zoom, masking, depth, animated
PNGs, upper panels, captions, branding, voice cleanup, cue timing,
benchmark comparisons and project-specific revisions.
Check built-in image generation access separately and report limitations.
Verify clips/, asset/, SFX/ and references/ and the ignored output/ path.
Check that client inputs, jobs, generated artwork and outputs stay local.

5. Test
Run the repository readiness check, unit tests and applicable update tests.
Use temporary synthetic media for a short technical smoke test. Check
video encoding and decoding, audio processing, speech recognition,
face detection, segmentation, text shaping, animated captions, graphics,
SFX mixing, 1080 x 1920 preview output and smooth playback capability.
Verify origin/main tracking and update readiness without changing remote
history. Record each result as passed, failed or untested with evidence.
Do not infer visual quality from a successful command.

6. Report and hand over
Report the folder, commit, hardware, installed versions, models, skill,
library, image generation access, tests, performance limits and open issues.
Explain where to add clips and branding, how to provide a script, find
previews, request revisions and use Update.cmd. Include the README's
first editing prompt with project, client, language, approved script,
creative direction, branding, target duration and additional instructions.

Use only free tools. Do not upload client material, push to GitHub, change
shared defaults, edit a client project or perform a final render. Ask for
help only when access, permissions or a manual step genuinely require it.

Only after all essential installation and verification checks pass, report
"INFRAHUB REEL KIT — READY FOR VIDEO EDITING".
Otherwise report "INFRAHUB REEL KIT — SETUP INCOMPLETE", explain the
remaining blockers and continue resolving anything within your control.
```

## Setup

**Manual alternative** · Use these steps if you prefer to install the kit yourself.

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
Project: [project name]
Client: [client name]
Language: [Marathi / Hindi / English]
Approved script: [paste here or send in the next message]
Branding: [left logo, right logo, outro or none]
Creative direction: [audience, style and key moments]
Target duration: [seconds or flexible]
Additional instructions: [optional]

Communicate in English. Preserve the approved script and caption language.
Verify setup and wait for the script. Watch and listen to every take.
Choose the strongest delivery, flag missing lines and never invent claims.
Read the full script and plan a visual or a clean presenter shot for each point.
Use built-in generation for relevant realistic transparent PNGs or scenes
when available. Use only supplied client logos and photos.
Keep client files local and use no paid services.
Use the presenter preset for a full 9:16 Full HD preview and a smooth copy.
Keep dialogue clear, sync effects to motion and compare with the benchmark.
Link both previews, captions, checks and review notes. Await final export approval.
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

Ask for changes with a timestamp. For example, **“At 00:08, reduce the zoom, use brand green for the keyword and soften the sound effect. Save a new version.”** Keep earlier versions and shared defaults intact. Final delivery needs separate approval.

## Team updates

After the owner announces an update, finish the current preview, run **Update.cmd** in the clone, wait for **READY** and reopen Codex. ZIP downloads cannot pull updates.

[Owner and employee guide](docs/TEAM.md) · [Job format](docs/JOB.md) · [Test history](docs/TESTED.md) · [Skill changes](docs/SKILL_IMPROVEMENTS_V3.md)

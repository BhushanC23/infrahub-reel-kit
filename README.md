![InfraHub Reel Kit · Install once. Keep every reel separate.](docs/reel-kit.svg)

[Install](#install-once) · [Start a reel](#start-a-reel) · [First prompt](#first-prompt) · [Review](#review-and-revise) · [Troubleshooting](#troubleshooting) · [Owner guide](docs/TEAM.md)

# One kit for the whole editing team

Each laptop gets one set of editing tools, models, sounds and references. Every reel gets its own takes, script, branding, review copies and history. Start a fresh Codex chat for each reel. You can come back to a project after closing the chat.

> **Using a team ZIP?** Extract it first, then open **START-HERE.html** in the extracted folder for an illustrated walkthrough and a copyable prompt.

## Install once

![Extract the ZIP, run Setup.cmd, open the kit folder in Codex, then run New-Project.cmd](docs/workflow.svg)

| Step | What to do | How to tell it worked |
| :-- | :-- | :-- |
| **01 · Get the kit** | On Windows x64, extract the approved team ZIP into a short, writable path such as `C:\InfraHub`. Use a new folder if a kit already exists. | Inside `InfraHub-Reel-Kit` you can see **Setup.cmd**, **engine** and **START-HERE.html**. |
| **02 · Install** | Connect to the internet. Double-click **Setup.cmd**. Let the packages and models download. | The window says **READY**. |
| **03 · Open in Codex** | Sign in to Codex. Add the folder containing **Setup.cmd** as a project. Start a new chat there. | Type `$infrahub` and look for **infrahub-manager** and **infrahub-reel**. |
| **04 · Start** | Double-click **New-Project.cmd** or ask the manager to create a reel. Use one method per video. | A numbered folder appears under `.local/Projects/<client>/`. |

**Already installed?** Skip straight to [Start a reel](#start-a-reel). Keep the installation in place. **Check-Setup.cmd** runs local diagnostics without reinstalling packages.

**Git teams** can clone an owner-approved release instead of extracting the ZIP. This pilot must be available on the selected branch. Check for **New-Project.cmd** before starting. See the [owner guide](docs/TEAM.md).

## Start a reel

### Set up branding once per client

Run **New-Client.cmd**. Enter the client and default language. Add approved transparent marks to **Logos**, fonts to **Fonts** and the end card to **Outro**. Ask Codex to map the filenames and confirm logo order before creating the first reel.

> “Set up North Studio using the files I added. Use mark.png on the left and end.mp4 as the outro. Save Marathi as the default. Show me the settings before creating a reel.”

A new project copies the current profile. A replacement logo in the client library applies to future projects. To make an unbranded reel, ask the manager to skip branding. Never borrow another client's marks.

### Give each video its own folder

Run **New-Project.cmd**. Enter a client, topic and language code. Choose **mr** for Marathi, **hi** for Hindi or **en** for English. The new folder opens automatically.

```text
.local/Projects/North-Studio/001-Summer-Care/
├── 01-Clips/       Put the original speaking takes here
├── 02-Script/      Save Approved-Script.txt in UTF-8
├── 03-Assets/      Branding, supplied photos and generated images
├── 04-Previews/    V01, V02 and every later review
├── 05-Final/       Reserved for separately approved delivery
├── 06-Review/      Feedback and edit history
└── .internal/      Codex manages jobs, analysis and speech cache
```

Place MOV, MP4, M4V, MKV or WebM takes directly inside **01-Clips**. Keep the spoken words in the script file and the editing instructions in chat. Use unique filenames for replacement takes or artwork.

## First prompt

**Starting from chat?** Paste this in a new chat at the kit root. If you already used the project wizard, replace the first instruction with “Resume North-Studio/001-Summer-Care” using your exact ID.

```text
$infrahub-manager
Create a new reel and show me where to put the footage.

Client: [client name]
Project: [video topic]
Language: [Marathi / Hindi / English]
Approved script: [local script file, pasted text or coming next]
Creative direction: [audience, style and key moments]
Branding: [saved profile, specific marks and outro, or none]
Target duration: [seconds or flexible]
Additional instructions: [optional]

Communicate in English. Preserve the production language.
Wait for my approved script and takes. Then use $infrahub-reel.
Review every take, flag missing lines and never invent claims.
Use only approved branding. Keep client media local.
Use the presenter preset. Check captions, mask edges and sound.
Return Full HD and smooth previews, captions and checks.
Wait for feedback before any final export.
```

## Review and revise

![Four reference frames showing title depth, scene context, an isolated prop and an upper panel](docs/frames/health.jpg)

**What to look for** · The opening protects the first word. The prop clears the presenter. Captions stay legible and the upper panel leaves space for the face. These frames are style references. Use fresh client-approved content.

| Open **My-Projects.cmd** | What to check |
| :-- | :-- |
| **Play smooth** · 540 × 960 | Watch the whole reel. Check pacing, voice sync and cue timing. |
| **Full HD** · 1080 × 1920 at 30 fps | Inspect hair, hands, masks, logos and text at full size. |
| **Captions** · captions.srt | Compare wording and timing against the approved script. |
| **Checks** · checks.json | Confirm frame count and audio measurements. Watch the actual video before approval. |

Reopen **My-Projects.cmd** to refresh the local list. It links to the latest completed preview for each reel. The full version history stays in **04-Previews**.

> “Resume North-Studio/001-Summer-Care from V01. At 00:08, soften the zoom and lower the effect. Preserve everything else. Save a new preview.”

![Second style example showing a layered title, floating object, warning panel and detail](docs/frames/river.jpg)

**For editors** · [Creative direction](.agents/skills/infrahub-reel/references/direction.md) · [Playbook](docs/PLAYBOOK.md) · [Project commands](docs/PROJECTS.md) · [Job schema](docs/JOB.md)

## Troubleshooting

| What happened | Next step |
| :-- | :-- |
| Setup stopped | Keep the last error. Check internet and free space. Ask the owner or IT about missing tools or policy restrictions. Rerun Setup.cmd after resolving the cause. |
| No skill suggestion | Reopen the kit root in Codex. Ask it to read AGENTS.md and both SKILL.md files in .agents/skills directly. |
| No clips found | Confirm the exact project ID and put the files directly in its 01-Clips folder. |
| Wrong logo or script | Stop before preview. Check the project's branding snapshot, approved script and job. |
| A preview is incomplete | Keep it for diagnosis. Ask for the last complete version and a new attempt. |
| Image generation unavailable | Use approved art or a clean presenter shot. Service access and quota are separate from installation. |

## Privacy and updates

Back up **.local** privately, including Clients and Projects. Keep it on local storage outside automatic cloud sync. Never distribute a working installation or force-add ignored files. Shared sounds and examples require owner clearance for redistribution.

**ZIP pilot** · Get the next package from the owner. Extract to a fresh folder, run Setup.cmd and copy your backed-up .local folder into the empty installation before starting a new reel. Keep the previous installation until you verify the projects.

**Git release on main** · After an owner announcement, finish rendering, back up work, run **Update.cmd**, wait for READY and reopen Codex. Stop on conflicts. [Release notes](CHANGELOG.md) · [Verification](docs/TESTED.md)

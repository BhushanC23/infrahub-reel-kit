# InfraHub Reel Kit

**Clips + approved script → editable Full HD preview.** For the team’s Windows x64 laptops. Codex plans the edit. Local tools process footage. Each revision goes into a separate folder.

[Watch the benchmark](references/benchmark.mp4) · [Editing playbook](docs/PLAYBOOK.md) · [Team updates](docs/TEAM.md) · [Job format](docs/JOB.md)

## First day • पहले एक बार

1. Get access to the team's private repo. Install Git for Windows or GitHub Desktop. **Clone** the repo into a short writable folder, for example `C:\Reels\InfraHub`. In GitHub Desktop choose **File → Clone repository**. You need the owner’s actual repository URL. ZIP copies cannot pull updates.
2. Open the cloned folder and run **Setup.cmd**. Leave internet connected. Setup uses Windows Package Manager for missing system tools and installs project packages and model weights. It can request Windows approval. Read the licences and accept only if authorised. See [setup details](docs/TEAM.md).
3. Wait for **READY**. If setup fails, send Codex the last error and ask it to fix setup first. You can rerun Setup. Opening the folder alone does not install software.
4. Open this same folder in Codex. The project skill lives in [SKILL.md](.agents/skills/infrahub-reel/SKILL.md). If the skill name does not appear, reopen the project and tell Codex to read that file directly.

## Every video • हर नया काम

Start with only the current job's files. Keep previous jobs backed up outside the working folder. Never clear a colleague's originals. Use a separate clone for simultaneous clients.

| Folder | What you do |
|---|---|
| **clips/** | Put the speaking videos here. MOV, MP4, M4V, MKV and WebM supported. |
| **asset/** | Optional transparent client logos, approved photos, PNGs, fonts or an outro. Leave empty for unbranded work. |
| **SFX/** | Team effects. Codex picks suitable sounds. |
| **references/** | Team examples for style. Keep these out of the new client's content. |

### Copy this first prompt

```text
$infrahub-reel
Project: [project or client name]
Language: [Marathi / Hindi / English]
Approved script: [paste script here or say "next message"]
Optional details: [logo order, key points, target duration, exceptions]

Pehle setup verify karo. Script milte hi clips dekh aur sun kar best takes select karo.
Benchmark style mein complete 9:16 Full HD review preview banao.
Zarurat par built-in image generation se original realistic transparent PNGs aur
scene images banao. Client footage upload mat karo. Paid API use mat karo.
Script ka meaning preserve karo. Preview, captions aur checks ke links do.
```

The script can follow in the next message. Codex handles the timeline and commands. You do not need to write JSON. If there are several distinct logos, specify left and right. If footage is missing for a line, Codex should flag it. Image generation depends on Codex access and available quota. If unavailable, the editor can still make a review from footage, captions and supplied assets.

## Review and change anything creative

Open **output → newest successful folder → preview.mp4**. It also contains the editable job, SRT, timeline, sample frames, audio and checks. A folder without preview.mp4 may be an incomplete run.

Try “8 seconds par zoom kam karo, yellow ki jagah brand green rakho, last photo change karo aur ek naya preview do.” Ask for any project-specific change. The benchmark guides version one. Later versions can change typography, branding, timing, colour, scene choices, motion, audio or composition. The previous version and shared defaults stay intact. Publishing and delivery export are separate decisions.

**Owner sent an update?** Finish your current preview. Run **Update.cmd** in the clone, wait for READY, then reopen the project in Codex. Keep local projects and client material private. See [owner and employee steps](docs/TEAM.md).

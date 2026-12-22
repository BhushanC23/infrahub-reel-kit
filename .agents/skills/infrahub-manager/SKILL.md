---
name: infrahub-manager
description: Start or resume InfraHub video projects, set up reusable client branding, find previews and manage revisions. Use for onboarding and project selection alongside infrahub-reel.
---

# InfraHub project manager

Use English with the editor. Preserve the production language of footage, approved copy and captions. Operate from the kit root. Read AGENTS.md and docs/PROJECTS.md. Use the installed .venv interpreter. Never run onboarding recursively.

## Route the request

- First launch or setup question. Check for .venv/Scripts/python.exe. Run engine/ready.py if installed. Otherwise use Setup.cmd once. Report any failing stage in plain English. Explain how to open the kit root in Codex.
- New client. Collect the client name, preferred language, approved logo order, outro and direction. Use projects.py client. Help map supplied files in that client's client.json. Never guess a logo or contact detail. Save reusable settings only when the user requests them.
- New reel. Ask only for missing client, topic and language. Reuse a confirmed profile, or use --unbranded for a clean reel. Run projects.py new once. Return the exact ID, links to 01-Clips and 02-Script, and the next action. Wait for the approved script and footage. A project already made with New-Project.cmd should be resumed.
- Continue. Use projects.py list and show. Resolve ambiguity before opening client content. Always identify the project in the reply. Never use global latest, move another project's takes or persist a shared active project.
- Edit. Read .agents/skills/infrahub-reel/SKILL.md for creative rules. Use docs/PROJECTS.md for project mode paths and commands. Apply the current brief over the saved branding snapshot, then shared creative defaults. Preserve private inputs and version all new art. Use only the selected project and shared kit resources.
- Revision. Confirm the requested source version. Inspect the prior job, edit history, original clip hashes and all referenced assets. Run projects.py revise, then edit only the new job. Record the requested change in 06-Review/Feedback.md. Re-render using --project and --job. Report any blocked, missing or changed inputs. Never modify the earlier version.
- Review. Provide direct links to smooth.mp4, preview.mp4, captions.srt and checks.json in the exact completed version. Report what was actually checked and what remains. Stop at preview. No uploads, publishing, paid services or automatic delivery.

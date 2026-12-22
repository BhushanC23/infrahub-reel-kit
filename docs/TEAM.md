# Owner and installation guide

Editors start with the [visual guide](../README.md) or START-HERE.html. Use one installation per laptop and separate .local projects per video. The private library is laptop-local. Share only cleared client profiles through your approved private process. Git does not synchronize projects.

## Pilot distribution

The current ZIP is a standalone test snapshot. Choose Extract All in File Explorer. Do not run setup inside the compressed folder. Use a short, writable directory away from cloud sync. Run Setup.cmd once and open the folder containing AGENTS.md in Codex. Keep the kit folder in place after setup.

Use the Git instructions below only after the owner publishes this release. The existing remote main may still be the single-reel release. Confirm New-Project.cmd exists. A local pilot branch cannot use Update.cmd until it is released on main. Never reset a pilot installation to force an update.

## Acceptance on a second laptop

1. Run Setup.cmd and Check-Setup.cmd. Record Windows version and the final status. Open the extracted root in a fresh Codex chat and confirm both skills are available.
2. Create two fictional clients, use the same clip filenames and different branding. Confirm both projects start at V01 and use only their own files.
3. Change the first client's saved logo. Create another reel and confirm the earlier branding snapshot stays intact.
4. Close the chat. Reopen the kit and request a revision from the first reel's V01. Confirm V02 is separate and the other client's preview is unchanged.
5. Open My-Projects.cmd and review both players, word shaping, source selection, masks and audio. No delivery export is needed.
6. Back up the whole .local directory. Preserve older single-reel clips, asset, output, script and job files separately. Do not copy virtual environments or replace an existing project tree.

## Build a clean package

From a reviewed clean commit, run the following locally. Choose a fresh filename for each release. Inspect the archive contents and media permissions before sharing.

```powershell
git archive --format=zip --prefix=InfraHub-Reel-Kit/ -o ../Reel-Kit-pilot.zip HEAD
.\.venv\Scripts\python.exe tests/check_release.py ../Reel-Kit-pilot.zip
```

## Install once per Windows x64 clone

Use Git for Windows or GitHub Desktop and a signed-in Codex account. A private repository with read access for employees is recommended. From GitHub Desktop choose Clone repository. In a terminal, the equivalent is

```powershell
git clone https://github.com/BhushanC23/infrahub-reel-kit.git InfraHub-Reel-Kit
Set-Location InfraHub-Reel-Kit
.\Setup.cmd
```

Setup needs internet access for the first install. It uses WinGet to install missing Python 3.12 x64, Node LTS with npm, FFmpeg with FFprobe, and Chrome if no supported browser is found. It passes WinGet's package and source agreement flags. If your organisation manages installations, have IT provision the system tools in advance. Use a current Windows App Installer. If a new executable is not found, reopen the terminal and rerun Setup. For Windows PowerShell script restrictions, consult IT. Never disable machine security policy.

The Python environment belongs to this clone. npm installs Playwright Core inside engine. Model weights, including multilingual faster-whisper small, recurrent video matting and YuNet, live in ignored models/. The initial model download is roughly 500 MB. Allow space for packages, media and working files. No GPU is required. The engine uses CPU inference. A dedicated Codex image generation entitlement or quota may be necessary for automatic illustrations. Setup cannot install or guarantee that service.

```powershell
# Existing standalone Python interpreter if automatic discovery fails
.\setup.ps1 -Python 'C:\Path\To\Python312\python.exe'
# Verify without further installation once set up
.\setup.ps1 -Offline
```

Readiness checks pinned hashes, Python package consistency, FFmpeg filters, codecs, model inference and browser text shaping. No client media is necessary. Keep the project root where it was installed. If you move computers, clone again and create a new environment. A short path helps on Windows. A Microsoft Visual C++ runtime may be needed if native DLL loading fails. Browser override is REEL_BROWSER. A model checksum mismatch means the owner should review the upstream change. Do not disable verification.

## Employee updates

1. Save ongoing work. Finish or stop any rendering first. Back up the active job and its assets.
2. Double-click **Update.cmd** in the cloned folder. It checks main and the working tree, fetches origin/main, checks that your branch can fast-forward, blocks incoming changes in private job folders, and merges without overwriting ignored files. Then it runs Setup again. Installation failure after a fast-forward leaves the new files in place. Rerun Setup after resolving the reported error.
3. Reopen the project in Codex, read CHANGELOG.md and ask for the next edit. Existing previews stay in output. To reproduce a previous review, keep its job file, inputs and the recorded Git revision.
4. If the update refuses to run, do not use reset, clean or force. Ask the owner to review the local changes. ZIP downloads need a fresh clone for updates.

## Owner releases

Verify that origin points to the private team repository before publishing. Inspect the candidate files and clearance checklist before sharing any client media.

For each update, add only the cleared changes to SFX/, references/, docs/, engine/ or the skill. Add a note to CHANGELOG.md about when and how to use each new effect. Codex reads the notes and picks clips by purpose. Merely adding audio does not change any existing timeline. Test a short preview, check the staged files, then publish your reviewed commit to main or merge it through a reviewed pull request. Tell employees to run Update.cmd. Only the owner should publish team defaults.

```powershell
git status --short
git add -- SFX references docs .agents/skills/infrahub-reel CHANGELOG.md
git diff --cached --stat
# After checking the exact staged material
git commit -m "Update team editing references and guidance"
git push origin main
```

Use explicit file paths for engine changes. Never force-add ignored media or share a ZIP of a working directory. Export a clean snapshot with git archive if a portable test copy is needed. The private repo should not contain employee jobs, source footage, customer logo packs, secrets or output directories.

## Clearance and distribution

The team library contains 483 supplied SFX and three examples. The benchmark contains identifiable people, logos and contact information. The two external references and effects were supplied for editing study. Team redistribution rights are unverified. Confirm authorisation for every shared item before publishing, even to a private repo. Remove uncleared media from the release and its shared history before publication. Never paste reference claims into a new client's script.

Poppins is bundled with fonts/OFL.txt. YuNet licence is in docs/yunet-license.txt. Model files are downloaded separately. For tool and model licences consult [RVM](https://github.com/PeterL1n/RobustVideoMatting), [OpenCV Zoo](https://github.com/opencv/opencv_zoo), [Whisper small](https://huggingface.co/Systran/faster-whisper-small) and the installed packages. No client media is required by the download code.

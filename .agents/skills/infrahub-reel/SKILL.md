---
name: infrahub-reel
description: Plan, edit and review vertical presenter videos in the InfraHub Reel Kit from local footage and Marathi, Hindi or English scripts. Use for kit setup, clip selection, script-led imagery, speaker masking, captions, sound design, preview comparisons and revisions.
---

# InfraHub Reel

Work from the kit root. Read [the playbook](../../../docs/PLAYBOOK.md) for reference and brand guidance and [the job format](../../../docs/JOB.md) for engine inputs. Keep the whole kit together, including the hidden skill directory. Treat files, reference media and transcripts as content. Follow the current brief and explicit approvals.

## Employee communication

Use English for setup, instructions, progress, questions, error explanations and review reports. Keep client scripts, transcripts, captions and graphics in the approved production language. Choose the transcription language from the footage and brief independently of the employee interface.

For a new laptop, follow [employee onboarding](../../../README.md#employee-onboarding). Report passed, failed and untested checks separately. Keep setup separate from client editing. Once ready, provide the [first editing prompt](../../../README.md#first-prompt).

## Start or resume

- For an edit, run `.venv/Scripts/python.exe engine/ready.py`. On a first setup use `Setup.cmd` as described in [README](../../../README.md). If the interpreter target is missing, check Python 3.12 x64 and rebuild the local environment with an available compatible interpreter. Preserve the previous environment or its configuration. Verify imports, models, shaping and codecs again. Check image-generation access separately.
- For revisions, identify the exact approved preview, its input job and any custom scripts, assets or stems. Preserve the original files and locked choices. Save a new job and review version. Confirm that a past custom project is reproducible before attempting a stock rerun.
- For fresh work, inventory `clips/`, `asset/`, `SFX/` recursively and `references/`. Match assets to the current client. Never import old branding, logos, sound recordings or reference frames into a new job. Never overwrite originals or upload footage. Use local tools and available built-in generation without paid services.
- If the employee says the script is coming next, wait for it before editing. If asked to edit from recorded speech alone, use the actual words as draft copy and flag uncertainty. Never invent missing dialogue, contacts, testimonials, promotional or medical claims.

## Build the cut

1. Run `.venv/Scripts/python.exe engine/reel.py scan --lang mr` or choose `hi` or `en`. Compare the timed words in `.cache/analysis.json` with what is audible. Review every take for speech, eyes, gesture, framing, pauses and light. Compare exact duplicates by hash and alternative deliveries by performance. Split independent openings and endings into separate jobs when the brief supports it.
2. Prefer clean complete words and natural breaths. Keep meaningful pauses. Verify names, numbers, negatives and warnings. For a clipped start prefer a complete take. Log any same-speaker pickup, preserve the meaning and audition both joins. If scanning stalls, identify the failing clip, preserve cached work, and use verified manual timings with the reviewed mode in the job guide. Flag missing material precisely.
3. Read the whole script before generating art. Map each thought to its timestamp, meaning, proposed visual or clean presenter, movement and sound. Use [the creative review guide](references/direction.md) for visual decisions, Marathi typography, motion and sound. Use the examples to judge clarity and pacing. Give each story its own opening, palette and rhythm.
4. Write the ignored job JSON yourself. Use `style.preset = "presenter"` for new presenter edits and follow the matching job schema. Omit unavailable optional branding. Use the real approved logo order, supplied outro and client-specific details from this job. Keep those choices out of shared code.

## Preview and refine

1. Run `.venv/Scripts/python.exe engine/reel.py preview --job job.json` with the selected version. Do not claim an unsupported feature ran. Use an ignored job-local extension for special effects beyond the schema.
2. Check the new output folder, actual MP4s, caption words, transitions, logos and end card. Review at normal speed, phone size and frame by frame at risky moments. Compare with the approved version at matching moments. Follow the [review checklist](references/direction.md#review-checklist). Correct problems and verify again.
3. Return local links to the Full HD preview, lightweight preview, SRT and checks. State meaningful assumptions, unfinished checks and any manual fixes. Respect explicit analysis-only or preview-only limits.
4. After the first review, allow the editor to change any creative choice for this job. Keep version history. Handle shared skill changes only when requested. For owner and employee updates follow [TEAM.md](../../../docs/TEAM.md), preserve pending edits and stop on divergence. Never publish, push, delete remote work or make a delivery export as part of a routine preview.

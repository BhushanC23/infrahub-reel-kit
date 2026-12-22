# Presenter reels • V3 skill improvements for review

Historical design notes. For the current implementation use the [presenter preset](JOB.md#presenter-preset-for-new-edits) and [direction guide](../.agents/skills/infrahub-reel/references/direction.md).

## Read the script and design the sequence

- Read the complete recording transcript and client script before choosing art. Map each main idea to a visual, a placement, an entrance time, a rest position, an exit and a sound. Let related clauses share an asset.
- Review the actual PNG on light and dark backgrounds, including hands, alpha edges and shadows. A filename is insufficient evidence of its contents. Use realistic unbranded cutouts. Use approved assets for logos and actual client imagery.
- Alternate cutouts, a clean presenter, short behind-subject words, and occasional wide visual inserts as the material warrants. References guide quality and legibility. Vary the timing and motif by subject.

## Behind the presenter

1. Generate a recurrent matte for the moving presenter, resetting the state at each shot. Warm up on the opening frame. In the portrait pilot, a 576 × 1024 input with internal ratio 0.375 gave substantially more spatial detail than the earlier 288 × 512 input. Scale for the machine and inspect the edges at display resolution.
2. Stabilize the camera path with optical flow and smoothed face anchors. Use continuous eased digital push-ins and pullbacks. Avoid jumping to a new crop on each detector result. Keep logos and captions locked to screen space. Apply exactly the same camera transform and slide offset to the matte and source.
3. Smooth mask values only where adjacent frames agree. Keep moving boundaries current. Test a small expansion and feather around hair and shoulders. Inspect glasses, gaps between fingers, moving hair and any background people. If the object leaks onto the presenter, fix the matte or move the art before review.
4. Launch selected graphics from an occluded point inside the torso silhouette. Place the object behind the presenter throughout. Move it diagonally up and out in an arc, turning it toward the destination side as it scales up. A useful first pass at 30 fps is 12–17 frames to settle, with a slight overshoot. Leave important object details visible past the silhouette.
5. Start near 38% of the resting size. Aim for a readable resting width of roughly 30–48% of the frame as space permits. Turn from an opposing angle near 33° to an outward tilt near 12°. Follow with a quiet pendulum of about ±3° and a few pixels of drift. Ease back behind the body or cut with the shot. Avoid a repetitive bounce.
6. Add a subtle, feathered shadow from the transformed alpha. Apply subject occlusion to the shadow as well. Gently blur only the background during the entrance, hold and release. Keep the presenter, PNG, logos and captions sharp. Maintain premultiplied alpha through transforms.
7. Check that the arc clears logos, text, gesture zones and frame edges. No caption boxes. Avoid placing step indicators over the face during a panel move. Preserve clean client end cards.

## Sound direction

- Listen to candidate effects at their source rate. Exclude duplicates, corrupt files and inappropriate sounds. Choose a short directional sweep for motion and an occasional click, pop or tonal accent for a landing. Use complementary effects for successive ideas.
- Trim pre-roll and align the audible transient to the visible movement. Adjust the sound to the local voice and device. The pilot aligned sweep peaks near 0.18 s and landing accents near 0.43 s. It normalized the loudest 50 ms of individual effects to around −20 to −24 dBFS RMS with a peak cap. These are starting values, not delivery targets.
- Save an isolated effects stem and timecoded cue list. Duck music beneath speech. Check the mixed output by ear, including mono, and verify true peak and speech intelligibility. Listen for transients masking consonants, abrupt cuts and excessive repetition.

## Acceptance check before promotion

- Compare frames before launch, first reveal, maximum rotation, settled position, swing and exit. Inspect the rendered video at normal speed as well as frame steps. Measure timing and dropped frames separately from actual camera motion.
- Offer a single-stream lightweight viewer, Full HD review and a same-time previous-version toggle. Keep source footage, client settings, private renders, model caches and working paths out of shared changes.
- Validate on another machine before distribution. The original pilot used local extensions. The reusable preset now covers the opening, masked props, keywords, numbered tips, music ducking, aligned effects and playback copy. Keep project-specific art and score decisions outside shared code.

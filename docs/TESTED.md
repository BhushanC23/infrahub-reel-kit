# Local verification • multi-project pilot 0.2.0

- Windows 11 x64, Python 3.12, CPU inference and local Edge. All 16 unit tests passed. The local dummy Git update test passed a fast-forward, preserved local jobs, and blocked both a private .local path and a job conflict.
- Two fictional clients used the same test.mp4 name. Studio A used a saved test logo, extra font, moving prop and panel. Studio B used no branding. Both produced their own 96-frame 1080 × 1920 preview and 540 × 960 smooth copy at 30 fps. An unchanged revision reproduced the original preview SHA-256. A second revision changed the accent colour and resulted in a different video. Studio B reproduced its earlier hash.
- Tested the illustrated guide and dashboard in Edge. Searching for one synthetic client returned one matching reel. These are local HTML files. Run the launcher again to update the list.
- Still to verify on another laptop: first-time tool provisioning if missing, any trust prompts, production shots, branding choices, masking, audio and human review. Use the [acceptance checklist](TEAM.md). No private test jobs or caches belong in the ZIP.

# Local verification • pilot 0.1.0

- A clean snapshot on the development Windows x64 laptop installed the locked Python wheels and npm package, downloaded the checked model files and reached READY. It used an explicitly supplied existing Python 3.12 interpreter, installed FFmpeg, Node and browser. First-time WinGet installation on another laptop is still unverified.
- Two short renamed excerpts of the same pilot were used for a local smoke test. Both test versions decoded all 96 frames in 3.2 seconds of Full HD programme time. The first used empty brand inputs. The second exercised a project-specific caption colour, an existing transparent generated PNG, upper image panel and left logo. Both mixes measured −16.1 LUFS and −2.9 dBTP. Test inputs and renders are deliberately excluded from the release.
- The registered skill file passed the local skill validator. Five plan tests cover timing, phrase mode, script mismatch, invalid trim and input containment. The local update test checked fast-forward, setup invocation with a stub and rejection of a conflicting private job file. No external repository was modified.
- The built-in image tool is called by Codex when appropriate. A new generation on an employee account was not tested. A completely different client's material, other laptop hardware, long jobs, multilingual accuracy and phone UI clearance still require a pilot. Marathi ASR can miss words. Always compare with the approved script.
- The checked archive is a snapshot for review. Use a Git clone for ongoing team updates. Verify media permissions before distribution.

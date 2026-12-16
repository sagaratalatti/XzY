# XzY Intelligence v1.0.0

**16 December 2026 · Phase 6 · Installed for the current Codex user**

[Portable ZIP](xzy-intelligence-v1.0.0.zip) · [SHA-256](xzy-intelligence-v1.0.0.zip.sha256) · [Quality results](quality-v1.0.0.json) · [Routing cases](../tests/xzy-routing.json)

## What shipped

The ZIP contains one folder named `xzy-intelligence` with 50 files. These include the entry point, UI metadata, six wiki pages, six references, 24 procedures, nine templates and three Python helpers. It excludes episode files, recordings, project knowledge, credentials and test data. Use Python 3 for the helpers. For EP001, open the original project so Codex can find [the episode review history](../episodes/EP001-who-is-the-doer/reviews/feedback-log.md).

The archive, extracted directory and installed copy matched the repository source byte for byte. Every internal skill link resolves in the extracted folder. The archive digest is `6ce28d371aad5a8b555b7b0328b89770ae9801de00af2794d544de7d8a1b9eda`.

## Discovery and behavior

The Codex app server's local `skills/list` response for an empty directory changed from zero XzY entries to one enabled user skill at `~/.codex/skills/xzy-intelligence/SKILL.md`. Inside the source project the catalog lists both the repository and user copies. Both match today. Editing one copy does not update the other. Keep the repository as the source for future packages.

Four independent read-only Codex evaluators handled ten prompts. Five were follow-ups in the same evaluation sessions. The table records observed selections and responses. These are examples of routing behavior, with no statistical estimate of selection reliability.

| Request | Observed result |
|---|---|
| Explicit request for a brief on patience | Loaded the user skill and stopped at Review 1. |
| Four lines about speaking up in class | Selected the global skill in an empty project. Drafted four lines ending with a question. |
| Resume Who Is the Doer? | Selected XzY, verified the accepted v1 files and kept publication separate. |
| Use a Gunik Talk post offline | Selected XzY, treated the post as a lead and required independent verification. |
| Plan a Gurumata voice audition | Selected XzY and described delivery, cost and rights checks. No provider call. |
| Change L03 from mango to kite | Selected XzY, identified Review 3 and traced downstream audio, visual, caption and approval effects. |
| Preview portrait limitations | Selected XzY, reported the known defects and left phone playback unverified. |
| Explain choice versus habit | Skipped XzY and gave one sentence. |
| Two family holiday title cards | Skipped XzY and proposed two titles. |
| Congratulate Aarav on graduating | Skipped XzY despite a matching first name. |

## Verification

- The skill-creator validator accepted the source, extracted skill and installation. All nine project tests passed, including public forum restrictions, links, timing and approval handling.
- In temporary workspaces the extracted and installed helpers each started a new episode at Review 1. Changing a copy of L03 reopened Review 3. The prior digest and production request were rejected. Restoring the original recovered the earlier approvals. Approving the edit on the copy retained Reviews 1–2 and cleared 4–5. The real episode was unchanged by these simulations.
- Both copies reproduced the approved nine-line cue sheet from an unrelated directory. The final export checksum list matched the Review 8 decision. Both MP4s, the SRT, WAV and report verified. No production or publication was requested by these checks.
- SkillEvaluator 1.5.0 gave the extracted skill **91.5/100, A**, up from 77.5 after tightening discovery text and documenting prerequisites, script use and recovery. No high or critical quality findings. Four medium advisories remain. The cross-links in `references/research-standards.md` keep the evidence procedure connected to its template and discussion source. The entry point uses actual Python commands instead of assuming a `run_script` tool. Optional author and tag metadata were left unspecified.
- The strict dataset validator passed for seven positive and three negative cases with expected outcomes and assertions. This checks the test data. The observed decisions above came from the separate read-only evaluations. No paid model benchmark, Tier 2 similarity test, Tier 3 A/B score or security certification is claimed.

## Recheck

From the project root, with SkillEvaluator 1.5.0 and its Tier 3 validation dependencies available, use a temporary directory for the evaluation fixtures. Each final check below exited 0. The first CLI lookup exited 127 and the base package lacked Harbor for dataset validation. A temporary tool environment with the Tier 3 dependencies resolved both issues. The installed skill has no dependency on this evaluator.

```sh
python3 -B -m unittest discover -s tests -v
(cd releases && shasum -a 256 -c xzy-intelligence-v1.0.0.zip.sha256)
work=$(mktemp -d)
unzip -q releases/xzy-intelligence-v1.0.0.zip -d "$work"
skill="$work/xzy-intelligence"
diff -qr .agents/skills/xzy-intelligence "$skill"
diff -qr "$skill" "${CODEX_HOME:-$HOME/.codex}/skills/xzy-intelligence"
skillevaluator quality-check "$skill" -r json -o "$work/quality"
mkdir "$skill/evals"
cp tests/xzy-routing.json "$skill/evals/evals.json"
skillevaluator tier3 validate "$skill" --strict
```

---
name: xzy-intelligence
description: Use when researching, writing, storyboarding, producing or resuming XzY or Aarav and Gurumata episodes, including Gunik Talk leads, voice cues and QC. Skip unrelated philosophy or video tasks.
---

# XzY Intelligence

## Purpose

Identify the requested stopping point. Read [operating principles](wiki/operating-manual.md) and only the procedures needed from the [wiki](wiki/index.md).

| Request | Route |
|---|---|
| Investigate a proposition or challenge a conclusion | [Research and critique](wiki/navigation.md#investigate). Return a [graded answer](references/research-standards.md) with the best objection and sources. Stop there for research-only requests. |
| Find Gunik perspectives | [Public discussion](references/gunik-talk.md) then verify material claims independently. |
| Draft or revise dialogue | [Writing](wiki/navigation.md#write) using the research and character record. |
| Direct a scene or plan a complete episode | [Direction](wiki/navigation.md#direct). For a new episode start at the brief and follow review order. |
| Resume, approve, correct or restore | [Review protocol](wiki/review-protocol.md). Inspect saved state first. |
| Check a claim, review cuts or deliver final exports | [Quality review](wiki/navigation.md#check). Identify the affected line or shot. For delivery, verify both exports against the approved cuts and follow the [review protocol](wiki/review-protocol.md). |
| Connect production tools or prepare a sample | [Production integrations](wiki/tool-directory.md). Verify access and export local cues. Keep paid generation, external uploads and release decisions separate. |

## Prerequisites

Use Python 3 for the helpers. Resolve resources relative to this file and use the current project for XzY-Knowledge/ and episodes/. Only the public forum reader needs network access among these scripts.

| Script | Use |
|---|---|
| [workflow.py](scripts/workflow.py) | Resume or validate Reviews 1–5. Check the episode feedback log for Reviews 6–8. |
| [production.py](scripts/production.py) | Export cues for an approved storyboard and check any recorded WAV durations. |
| [gunik.py](scripts/gunik.py) | Read public forum discussions as leads for verification. |

## Example

For “Resume XzY EP001”, run this from the project root with the loaded skill directory in `SKILL_DIR`.

```sh
python3 -B "$SKILL_DIR/scripts/workflow.py" episodes/EP001-who-is-the-doer
```

## Troubleshooting

If the requested episode is missing, locate its project or ask for its path before creating files. If validation reports a stale approval, compare the current files with the [review history](wiki/review-protocol.md) and return to the first affected decision.

## Limitations

For a full episode use [workflow states](wiki/workflow-states.md). Distinguish draft previews from authorized work. Never infer episode acceptance from project approval. Return the requested artifact, limitations and current review decision. Keep specialist work within one conversation unless delegation is authorized.

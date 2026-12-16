# XzY Intelligence

**A research and production skill for illustrated conversations between Aarav and Gurumata.** Start with a question, test the strongest objection, and turn the findings into a timed script, storyboard and production plan. You can stop after research, revise one line or take an episode through final quality control.

[Download v1.0.0 ZIP](releases/xzy-intelligence-v1.0.0.zip?raw=true) · [Explore the pilot](episodes/EP001-who-is-the-doer/brief.md) · [Browse 24 procedures](.agents/skills/xzy-intelligence/wiki/navigation.md) · [Validation results](releases/validation-v1.0.0.md)

## Try the skill

> Start a 60-second XzY episode about patience. Aarav wants to help someone who keeps getting stuck. Give me only the creative brief and wait for Review 1.

The skill should return a proposed audience, central question, story premise and creative choices for approval. It should stop before scripting or generating media.

## Install

Choose **Codex**, **Claude Code** or **Claude on the web**. The same skill folder works across these installation layouts. The Python helpers use the standard library. No provider credentials are needed for offline checks.

For local use, run these commands in a macOS or Linux shell with Git and Python 3 available.

```sh
git clone https://github.com/sagaratalatti/XzY.git
cd XzY
```

If you are reviewing v1.0.0 before it reaches the default branch, run `git switch codex/xzy-skill-v1` in the fresh clone. Run the remaining shell commands from the repository root.

### Codex

Open the cloned repository in Codex. Codex discovers [the included skill](.agents/skills/xzy-intelligence/SKILL.md) under `.agents/skills/`. No copy is needed for this project.

For access from other projects, optionally install a personal copy. Skip this step if you already have XzY in `~/.codex/skills` or `~/.agents/skills`. Duplicate names can appear in the skill picker.

```sh
mkdir -p "$HOME/.agents/skills"
unzip -n releases/xzy-intelligence-v1.0.0.zip -d "$HOME/.agents/skills"
```

Start a new Codex session and enter this prompt in chat.

```text
$xzy-intelligence Start a one-minute episode about patience. Stop at Review 1.
```

You can also ask naturally, for example “Challenge the strongest claim in the XzY pilot.” See [Codex skill discovery](https://developers.openai.com/codex/skills/).

### Claude Code

Install the full folder for your account. To limit the installation to one project, use `.claude/skills` in that project instead of `$HOME/.claude/skills`.

```sh
mkdir -p "$HOME/.claude/skills"
unzip -n releases/xzy-intelligence-v1.0.0.zip -d "$HOME/.claude/skills"
```

Open Claude Code in the project, check `/skills` for XzY, then enter the following command in chat.

```text
/xzy-intelligence Start a one-minute episode about patience. Stop at Review 1.
```

See [Claude Code skills](https://code.claude.com/docs/en/skills) for installation scopes and invocation.

### Claude on the web

1. Download the [skill ZIP](releases/xzy-intelligence-v1.0.0.zip?raw=true). Keep it compressed. GitHub’s **Download ZIP** button downloads the entire repository.
2. In [Claude Plugins](https://claude.ai/plugins), select **Add → Upload plugin** and choose the skill ZIP. If your sidebar shows **Customize**, use **Customize → Skills → + → Create skill → Upload a skill**.
3. Enable the skill and try the prompt above. Provide your episode files separately when resuming a project. Script execution and network access depend on your workspace settings.

See [Anthropic’s skill upload guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

**Updating an installation** — The commands use `unzip -n` to preserve existing files. For upgrades, extract the new version into an empty directory, compare it with your installed folder, and back up local changes before replacing the folder. Keep episode files outside the skill directory.

## How an episode works

| Review | What you decide |
|---|---|
| 1 · Creative brief | Question, audience, language, duration and emotional goal |
| 2 · Research | Evidence, counterarguments and what remains unresolved |
| 3 · Dialogue | Exact wording, pacing and character voices |
| 4 · Direction | Appearance, gestures, acting and continuity |
| 5 · Storyboard | Shot order, timing, scene prompts and production routes |
| 6 · Production | Character references, auditions, sample, provider uploads and budget |
| 7 · Rough cuts | Landscape and portrait edits, with revisions by timestamp |
| 8 · Final exports | Named versions, captions, audio, checksums and QC findings |

The [workflow helper](.agents/skills/xzy-intelligence/scripts/workflow.py) checks versioned approvals for Reviews 1–5. Changing approved dialogue reopens Review 3 and requires downstream review. Record production decisions for Reviews 6–8 in the episode feedback log. Approval of the final files leaves publication and commercial clearance separate.

The [pilot](episodes/EP001-who-is-the-doer/script/dialogue.md) asks whether Aarav chose the thought that led him to raise his hand. Follow the [research](episodes/EP001-who-is-the-doer/research/investigation.md), [storyboard](episodes/EP001-who-is-the-doer/script/storyboard.md), [voice cues](episodes/EP001-who-is-the-doer/production/cues.csv) and [review history](episodes/EP001-who-is-the-doer/reviews/feedback-log.md). The public example includes text and timing data. Original recordings, artwork, renders and account records stay in the production workspace.

## Verify a checkout

```sh
(cd releases && shasum -a 256 -c xzy-intelligence-v1.0.0.zip.sha256)
python3 -B -m unittest discover -s tests -v
python3 -B .agents/skills/xzy-intelligence/scripts/workflow.py episodes/EP001-who-is-the-doer --check
python3 -B .agents/skills/xzy-intelligence/scripts/production.py episodes/EP001-who-is-the-doer
```

Expect a valid ZIP, nine passing tests, recorded Reviews 1–5 and nine cue rows. A fresh clone reports recording durations as `pending` because the WAVs are local. The [saved CSV](episodes/EP001-who-is-the-doer/production/cues.csv) preserves the pilot measurements.

## Optional integrations

- [Gunik Talk](.agents/skills/xzy-intelligence/references/gunik-talk.md) provides public discussion leads. The read-only helper needs network access. Verify claims against independent sources before using them in dialogue.
- [Production procedures](.agents/skills/xzy-intelligence/wiki/tool-directory.md) cover ElevenLabs, Google Flow, TalkingPhotos, VideoExpress and Canva. Configure provider access separately. Confirm inputs, budget and permissions before uploads or paid work.
- The [project knowledge library](XzY-Knowledge/index.md) and [episode records](episodes/EP001-who-is-the-doer/) live in this repository. The portable ZIP contains only the skill, templates, references and scripts.

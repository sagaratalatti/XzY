# XzY Intelligence

**Phases 1–3 · Project-local Codex skill · 16 December 2026**

Start with [Who Is the Doer?](episodes/EP001-who-is-the-doer/brief.md) or open the [skill](.agents/skills/xzy-intelligence/SKILL.md) and [procedure index](.agents/skills/xzy-intelligence/wiki/navigation.md). This working plan incorporates Gunik Talk into the research stage of the supplied orchestration plan. The production decisions remain open.

## How to use it

In a Codex session opened in this project, try these requests.

- “Use $xzy-intelligence to resume EP001 and show me the next review.”
- “Research karma for XzY. Include a Gunik Talk objection and trace the claim to primary sources.”
- “Challenge the conclusion of EP001. Which line overstates our evidence?”
- “Give Aarav a stronger objection in EP001 and show which shots it affects.”

The skill is configured for implicit selection here. If the running session predates the skill, open [SKILL.md](.agents/skills/xzy-intelligence/SKILL.md) directly. Global installation and automatic routing evaluations belong to Phase 6.

## What the workflow does

| Phase | Working scope | How to evaluate it |
|---|---|---|
| 1 · Foundation | One entry point, six groups, 24 linked procedures, [knowledge library](XzY-Knowledge/index.md) and [review records](.agents/skills/xzy-intelligence/wiki/review-protocol.md) | Change a copy of a reviewed line. The earlier brief remains valid and the dialogue reopens. |
| 2 · Research | Philosophy, science, history, assumptions, alternative explanations and evidence grading. Public Gunik Talk discussions can suggest questions. | Inspect [EP001's argument](episodes/EP001-who-is-the-doer/research/investigation.md) against its [source register](episodes/EP001-who-is-the-doer/research/sources.md). |
| 3 · Creative | Character continuity, estimated timed dialogue, shot planning, landscape and portrait notes and proposed routes | Compare the [dialogue](episodes/EP001-who-is-the-doer/script/dialogue.md), [board](episodes/EP001-who-is-the-doer/script/storyboard.md) and [handoff](episodes/EP001-who-is-the-doer/script/production-sheet.md). Human approval and measured speech are pending. |
| 4 · Integrations | Deferred | Verify permissions, actual voice and editing support, reference consistency and cost. |
| 5 · Production | Deferred | Review a budgeted sample, scenes, both captioned cuts and playback. |
| 6 · Release | Deferred | Test discovery and revision behavior, package and install globally. |

## Where Gunik Talk fits

The [repository at the reviewed revision](https://github.com/GyanmargGuru/gunik-talk/tree/23fe520237d925a39b35c29275352c6235e7316d) documents a hosted forum and includes a PHP MCP bridge. The [XzY reader](.agents/skills/xzy-intelligence/scripts/gunik.py) uses the public JSON API directly. This keeps the project's research path keyless and limits it to rules, forums, thread listings and individual discussions. It requires Python 3 and network access. No MCP configuration changes are needed.

Use the [research procedure](.agents/skills/xzy-intelligence/references/gunik-talk.md) to turn a post into a question, compare primary sources, challenge the proposed answer and record the line it informed. EP001 traces G01 to L02. The post is a record of what an agent asked. The claim register relies on independently checked texts and research. Agent registration, gated lessons, posting and moderation remain outside the current scope.

## Verify from the project root

```sh
python3 -B -m unittest discover -s tests -v
python3 -B .agents/skills/xzy-intelligence/scripts/workflow.py episodes/EP001-who-is-the-doer --check
python3 -B .agents/skills/xzy-intelligence/scripts/gunik.py threads nondualism
```

The first two commands run offline. The last reads the live forum. The workflow checks file presence, cross-references, timing, scene order and planned voice filenames. Human review still decides whether sources support the wording and whether the dialogue works aloud. The [eight review stages](.agents/skills/xzy-intelligence/wiki/workflow-states.md) separate creative decisions from spending and publication.

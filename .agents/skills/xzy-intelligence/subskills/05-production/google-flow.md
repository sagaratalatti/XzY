# Google Flow

| Decision | Procedure |
|---|---|
| When to invoke | To plan interacting characters. |
| Required inputs | Two reference profiles, blocking and speech order. |
| Procedure | Specify entrance and exit poses, screen sides, gaze and turn-taking. Plan separately timed audio until input support is proven. |
| Available tools | [production standards](../../references/production-standards.md) and [Google Flow](https://flow.google.com/). See [integration checks](../../wiki/tool-directory.md). |
| Verification | Check for identity swaps and overlapping lines. |
| Worked example | Keep Aarav left as Gurumata offers a pencil. |
| Failure prevented | Assuming the model will assign the right voice. |
| Output | Interaction prompt with a split-shot fallback. |
| Review checkpoint | Is interaction needed in one shot? |
| Related skills | [Canva editing](../05-production/canva-editor.md) |
| Return to orchestrator | [Return](../../SKILL.md) with routing constraints for Review 5 or verified capabilities and remaining sample requirements for Review 6. |

## Account check and sample

Use the manual video settings. Inspect Ingredients or Frames, model, orientation, resolution and duration. Set one output for a quote. Record required watermarking. Check native speech and reference restrictions before assuming external voice sync. Restore settings after checking.

When a shot exceeds the model limit, plan a cut outside the handoff. If S04 fails, offer before and after inserts for review.

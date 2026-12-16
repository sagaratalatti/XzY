# TalkingPhotos

| Decision | Procedure |
|---|---|
| When to invoke | To plan a single speaking character. |
| Required inputs | Portrait direction, line ID and framing. |
| Procedure | Specify face angle, minimal gesture, audio filename and two reference crops. Flag native voice or upload support for a sample. |
| Available tools | [production standards](../../references/production-standards.md) and [TalkingPhotos](https://app.talkingphotos.ai/#/homepage). See [integration checks](../../wiki/tool-directory.md). |
| Verification | Identify occlusion, mouth visibility and crop risks. |
| Worked example | Keep Gurumata's mouth clear as she looks at Aarav. |
| Failure prevented | A crop hiding lip movement. |
| Output | Single-speaker shot brief. |
| Review checkpoint | Which crop needs a test? |
| Related skills | [ElevenLabs](../05-production/elevenlabs.md) |
| Return to orchestrator | [Return](../../SKILL.md) with routing constraints for Review 5 or verified capabilities and remaining sample requirements for Review 6. |

## Account check and sample

For illustrated shots, select 2D/3D Cartoon Video and confirm the 2D style. Match the character to its original aspect ratio. The consistent-character image field showed a 5 MB limit. Open a Media Library folder → Upload File to confirm WAV or MP3 support, then use Choose Audio → Import Audio. Recheck usage limits before submitting a render.

Check character slots and ratio selection, then locate recorded audio, lip sync and MP4 download. After sample authorization, use an approved near-frontal portrait per ratio. Keep eyes and mouth clear. Compare L02 mouth timing at the pause and end. Test S03’s sustained raised hand before reuse.

If the angle or crop fails, propose a closer speaking shot with the hand in a separate cutaway.

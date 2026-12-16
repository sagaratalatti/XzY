# Tools and limits

Use available web research and primary documents for verification. Use [Gunik Talk](../references/gunik-talk.md) to discover questions and objections. Do not treat multiple agents repeating a claim as corroboration.

The [AI Director project](https://github.com/tomatoparkdao/omniailab-ai-director) informs the sequence of format, emotional beats, references, camera choices and shot review. These are original XzY procedures. No director plugin is required.

## Phase 4 · Production integrations

1. Run `python3 -B SKILL_DIR/scripts/workflow.py EPISODE_DIR --check`. For production handoff, resolve any pending review first. Keep new evidence outside the approved script files.
2. Run `python3 -B SKILL_DIR/scripts/production.py EPISODE_DIR` for the [cue sheet](../scripts/production.py). Save successful CSV output under production/ with the episode. Compare its digest to approval 5 before reuse. Start and end are estimated windows. “Speak by 58s” in a performance note specifies an absolute deadline. Missing audio stays pending. The helper measures PCM WAV duration in audio/ and rejects empty or overlong takes. Check actual speech placement, pauses and lip movement separately. Read S04 or other mixed routes against their cut list. Each row repeats its scene prompt for reference. Generate only once per planned shot.
3. Open the relevant [vendor procedure](navigation.md#plan-production). Prefer an available MCP plugin, then an authorized direct API, then the authenticated browser. Check the intended workspace. Never record credentials or copy session data. If a login is required, let the user sign in. Use an empty project for interface checks and reuse it on subsequent runs. Keep automatic generation off.
4. Record the date, review digest, access, controls inspected, quoted usage, remaining unknowns and fallback in production/integrations.md. Distinguish vendor documentation, visible controls, completed tests and approved results. Recheck pricing and permissions at the point of use.
5. For Review 6, specify the sample lines, reference images, voices, destinations, output count, formats and credit limits. Confirm permission for the particular inputs and cost before uploading or generating. Stop on changed cost, unexpected restrictions or failed jobs. Check existing job status before retrying. Follow [production standards](../references/production-standards.md) and obtain sample acceptance before full generation. Publishing is a separate decision.

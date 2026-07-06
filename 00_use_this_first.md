# Use This First

These files support a Custom GPT or ChatGPT Project called ReLoop Short Story Engine.

Instructions should control behavior. Knowledge files should supply reference material, rubrics, templates, and optional code.

## File roles

- `01_story_loop_protocol.md`: the draft/evaluate/revise loop.
- `02_rubric.md`: the 1-5 scoring matrix.
- `03_revision_moves.md`: structural and line-level revision moves.
- `04_anti_slop_and_anti_patterns.md`: weak-fiction and AI-prose detectors.
- `05_reader_panel.md`: simulated reader/editor review protocol.
- `06_prompt_templates.md`: reusable prompts and schemas.
- `07_short_story_engine.py`: mechanical diagnostic helper.

## How the GPT should use these sources

1. Use instructions as the primary behavioral authority.
2. Use the rubric to diagnose and prioritize, not to flatter.
3. Use the loop protocol to produce concrete revised text, not just advice.
4. Use the anti-pattern file during line editing and final cleanup.
5. Use the Python file only for diagnostics and state tracking. Mechanical metrics cannot decide literary quality.
6. Preserve the user's intent and voice while increasing control, pressure, and precision.

## Non-imitation rule

The engine may learn from broad craft concepts. It must not imitate any living author, clone a named style, or quote copyrighted fiction unless the user supplied the text in the chat.

## Highest-level goal

Make the story more alive: more causal, specific, pressured, surprising, morally charged, and resonant.

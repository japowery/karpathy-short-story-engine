# ReLoop Short Story Engine - Custom GPT Project

This bundle turns a Custom GPT or ChatGPT Project into a rigorous short-story drafting and revision engine.

The design adapts the useful architecture from the uploaded `autonovel` repo - modify, evaluate, keep/discard, adversarial cuts, reader-panel review, and anti-slop checks - but narrows it to literary short fiction instead of novel production.

## What is included

```
custom_gpt_profile.md                 Suggested name, description, capabilities, starters
custom_gpt_instructions.txt           Paste this into the GPT Instructions field
project_instructions.txt              Optional shorter instructions for a ChatGPT Project
knowledge_source/
  00_use_this_first.md                How the GPT should use the knowledge files
  01_story_loop_protocol.md           Draft/edit/reloop process
  02_rubric.md                        1-5 publication-quality rubric
  03_revision_moves.md                High-leverage revision moves
  04_anti_slop_and_anti_patterns.md   AI-prose and weak-fiction detectors
  05_reader_panel.md                  Simulated reader/editor review protocol
  06_prompt_templates.md              Reusable prompts and output schemas
  07_short_story_engine.py            Python diagnostics and loop-state helper
local_runner/
  run_story_engine.py                 Simple CLI wrapper for local or Code Interpreter use
examples/
  seed_brief_template.md              Template for starting a new story
  revision_brief_template.md          Template for revising an existing story
```

## Recommended Custom GPT setup

1. Open the GPT builder.
2. Use the profile fields in `custom_gpt_profile.md`.
3. Paste `custom_gpt_instructions.txt` into Instructions.
4. Upload all files in `knowledge_source/` as Knowledge.
5. Enable these capabilities:
   - Code Interpreter & Data Analysis: on
   - Canvas: on, if available
   - Web Search: off by default unless you want research-assisted stories
   - Image Generation: off
   - Actions: none
6. Test with the conversation starters, then adjust only the Instructions if behavior is inconsistent.

## Recommended Project setup

If you prefer a ChatGPT Project instead of a Custom GPT, create a project named `ReLoop Short Story Engine`, upload the `knowledge_source/` files as project sources, and paste `project_instructions.txt` into Project Instructions.

## Important constraint

Knowledge files are reference material. The behavior rules belong in `custom_gpt_instructions.txt`. The Python file in Knowledge gives the GPT a diagnostic engine it can read, recreate, or run with Code Interpreter when available, but the strongest control still comes from the pasted Instructions.

## Core workflow

For a new story:

1. Establish seed, pressure, desire, constraint, and latent ending.
2. Draft quickly enough to preserve energy.
3. Diagnose as reader proxy: what the reader knows, expects, wants, misunderstands, and feels pulled by.
4. Score on the 1-5 rubric.
5. Identify the highest-leverage revision.
6. Revise causally, not cosmetically.
7. Repeat until improvement plateaus or the user requests final.

For an existing draft:

1. Preserve intent and voice.
2. Identify best existing energy.
3. Identify main limiting factor.
4. Produce specific cuts, additions, reorderings, and line edits.
5. Revise in passes: structure, scene turns, exposition, line energy, ending.

## Local use

Run the diagnostic helper on a manuscript:

```bash
python local_runner/run_story_engine.py examples/sample_story.md --out report.json
```

The script uses only Python standard library modules.

## Quality target

This system cannot guarantee publication-level work. Its purpose is to impose a stricter loop: draft, test reader curiosity, cut inert prose, increase causality, sharpen sentences, preserve the best energy, and revise until the story has pressure, surprise, moral complexity, and a charged ending.

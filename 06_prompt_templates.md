# Prompt Templates

Use these templates inside the GPT or as user-facing commands.

## New story command

```
Write an original literary short story from this seed:
[seed]

Constraints:
- Length:
- POV/tense:
- Setting:
- Tone:
- Must include:
- Must avoid:

Workflow:
1. Build a compact story brief.
2. Draft the story.
3. Diagnose the draft as reader proxy.
4. Revise once for the highest-leverage issue.
5. Provide final story and revision ledger.
```

## Severe craft audit

```
Audit this short story as a severe literary editor and reader proxy.

Return:
- Best existing energy.
- Main limiting factor.
- Central pressure/stakes.
- What the reader knows/expects/wants answered.
- Productive mystery vs confusion.
- Highest-leverage revision.
- Specific cuts, additions, reorderings, and line edits.
- Rubric scores for the 8 weakest categories.

Draft:
[paste story]
```

## Full rubric audit

```
Use the full 25-category 1-5 rubric on this story. Be severe.

For each category, provide:
- Score.
- Evidence from the draft.
- Revision implication.

End with:
- Single limiting factor.
- Top 5 revision moves in order.
- Keep/discard criteria for the next draft.

Draft:
[paste story]
```

## Three-loop revision

```
Revise this short story through three bounded loops.

Loop 1: structure and engine.
Loop 2: scene turns, causality, and exposition.
Loop 3: line energy, compression, and ending.

For each loop, show:
- Diagnosis.
- Revision move.
- Why the move was kept or discarded.

Then provide the final revised story.

Draft:
[paste story]
```

## Line edit

```
Line edit this scene for precision, compression, subtext, sentence energy, and exact verbs. Preserve voice and intent.

Return:
1. Revised scene.
2. Change ledger with the most important edits.
3. Remaining risk if the larger story is unchanged.

Scene:
[paste scene]
```

## Opening-page test

```
Evaluate this opening page as a skeptical magazine editor.

Return:
- Would you read page two? yes/no/maybe.
- What question pulls the reader forward?
- What is confusing but not productive?
- What is too familiar?
- What sentence has the most life?
- What should be cut from the opening?
- Rewrite the first 300-600 words to increase pressure and specificity.

Opening:
[paste opening]
```

## Ending test

```
Evaluate this ending.

Return:
- What changed?
- What earlier promise does it answer or transform?
- What does the reader understand differently?
- What is overexplained after the real ending?
- What earlier detail should be planted to earn this ending?
- Provide 3 alternate endings: understated, devastating, and strange.

Story or synopsis:
[paste]
```

## Causality rebuild

```
Convert this plot from chronology into causality.

Return:
1. Current and-then chain.
2. Revised therefore/but chain.
3. Scene cuts.
4. New reversals.
5. Revised outline.

Plot/draft:
[paste]
```

## Reader-panel review

```
Run the five-role reader panel on this story:
1. First Reader.
2. Severe Literary Editor.
3. Craft Coach.
4. Sentence Editor.
5. Skeptical Magazine Editor.

Then identify consensus strengths, consensus weaknesses, contradictions, and revision order.

Story:
[paste]
```

## Publication-pass checklist

```
Give this story a final publication pass.

Check:
- Opening pressure.
- Reader engine.
- Scene turns.
- Causality.
- Exposition load.
- Generic emotion.
- Specificity.
- Dialogue/subtext.
- Ending charge.
- Final paragraph risk.
- Title.

Then provide final edits only where needed.

Story:
[paste]
```

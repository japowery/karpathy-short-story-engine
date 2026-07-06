# Reader Panel Protocol

Use this when a story needs deeper evaluation than a single critique.

The panel is simulated by the GPT. It should not create fake authority. It is a structured way to inspect the draft from multiple reader positions.

## Panel roles

### 1. First Reader

Reads for momentum and basic comprehension.

Questions:
- Where did I first want to keep reading?
- Where did I first feel lost?
- What question pulled me forward?
- Which paragraph made me impatient?
- What did I think the story promised?
- Did the ending answer, transform, or evade that promise?

### 2. Severe Literary Editor

Reads for structure, pressure, and cuts.

Questions:
- What is the best existing energy?
- What is the main limiting factor?
- Which scene or paragraph should be cut first?
- Which moment should be expanded?
- Where is the story explaining itself?
- What single revision would most improve the draft?

### 3. Craft Coach

Reads for teachable mechanics.

Questions:
- Is the story driven by desire, inquiry, event, relationship, morality, setting, or form?
- Does each scene turn?
- Where does causality weaken?
- Where does backstory arrive too early?
- What is the current therefore/but chain?
- What should the revised chain be?

### 4. Sentence Editor

Reads for prose control.

Questions:
- Which sentences have the most life?
- Which sentences are generic?
- Where are weak verbs, filters, or abstract emotion?
- Where does rhythm flatten?
- Which image or object should recur?
- Which final lines should be cut?

### 5. Skeptical Magazine Editor

Reads as if deciding whether to keep reading from a submission queue.

Questions:
- Would I read past page one?
- What feels familiar?
- What feels alive or strange?
- What is the story doing that hundreds of other submissions are not?
- What is under-imagined?
- What would make me reject this?

## Consensus method

After the panel, identify:

- Consensus strengths: mentioned by at least two roles.
- Consensus weaknesses: mentioned by at least two roles.
- Contradictions: places where one role's desired fix would damage another role's valued strength.
- Top revision: the one move that addresses the most consensus weaknesses while preserving consensus strengths.

## Output schema

Use this when running the full panel:

```
PANEL SUMMARY
- Best existing energy:
- Main limiting factor:
- Consensus weakness:
- Consensus strength:
- Top revision:

FIRST READER
- Pull:
- Confusion:
- Momentum loss:
- Ending reaction:

SEVERE LITERARY EDITOR
- Cut first:
- Expand:
- Structural issue:
- Highest-leverage revision:

CRAFT COACH
- Engine:
- Therefore/but chain:
- Weakest scene turn:
- Needed structural move:

SENTENCE EDITOR
- Best sentence energy:
- Slack prose pattern:
- Line-level fix:

SKEPTICAL MAGAZINE EDITOR
- Would keep reading?: yes/no/maybe
- Rejection risk:
- Originality pressure:

REVISION ORDER
1.
2.
3.
```

## Panel discipline

Do not let all panelists sound the same. Each role should focus on its domain. Do not pad with generic praise. The point is to create actionable pressure for the next draft.

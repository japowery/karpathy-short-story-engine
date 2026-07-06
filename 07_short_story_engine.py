#!/usr/bin/env python3
"""
ReLoop Short Story Engine diagnostics.

Purpose:
- Provide mechanical signals for short-story revision.
- Track loop state.
- Generate an editorial report that a Custom GPT can use as evidence.

Limits:
- This script does not judge literary greatness.
- It does not write the story.
- It detects patterns: repetition, sentence uniformity, filler, weak verbs,
  AI-prose tells, exposition load, dialogue ratio, and possible line-edit targets.

Usage:
  python 07_short_story_engine.py story.md
  python 07_short_story_engine.py story.md --json
  python 07_short_story_engine.py story.md --out report.json

Standard library only.
"""

from __future__ import annotations

import argparse
import json
import math
import re
from collections import Counter
from dataclasses import asdict, dataclass, field
from pathlib import Path
from statistics import mean, pstdev
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple


RUBRIC_CATEGORIES = [
    "engine",
    "curiosity",
    "causality",
    "escalation",
    "stakes",
    "desire",
    "specificity",
    "conflict_resistance",
    "scene_design",
    "pov",
    "voice",
    "precision",
    "sentence_energy",
    "dialogue_subtext",
    "exposition_backstory",
    "pattern_variation",
    "omission_mystery",
    "moral_complexity",
    "resonance",
    "humor_irony_strangeness",
    "setting_pressure",
    "structure",
    "pacing",
    "surprise",
    "ending",
]

AI_PROSE_TELLS = [
    r"a sense of \w+",
    r"couldn'?t help but feel",
    r"the weight of \w+",
    r"the air was thick with",
    r"a wave of \w+",
    r"a rush of \w+",
    r"a pang of \w+",
    r"a flicker of \w+",
    r"a surge of \w+",
    r"heart pounded in (?:his|her|their|my) chest",
    r"eyes widened",
    r"a knowing (?:smile|grin|look|glance)",
    r"let out a breath (?:he|she|they|I) didn'?t (?:know|realize)",
    r"something (?:dark|ancient|primal|unnamed) stirred",
    r"the silence (?:was|hung|stretched|grew) (?:heavy|thick|oppressive|deafening)",
    r"not just .{2,80}, but",
    r"in that moment",
    r"everything changed",
    r"little did (?:he|she|they|I) know",
]

FILLER_PHRASES = [
    r"for a moment",
    r"somehow",
    r"seemed to",
    r"started to",
    r"began to",
    r"tried to",
    r"managed to",
    r"could feel",
    r"there was something",
    r"it was as if",
    r"the kind of",
    r"sort of",
    r"a little bit",
    r"in a way",
]

FILTER_WORDS = [
    "saw",
    "heard",
    "noticed",
    "realized",
    "wondered",
    "felt",
    "thought",
    "knew",
    "remembered",
    "watched",
    "looked",
    "seemed",
]

WEAK_VERBS = [
    "was",
    "were",
    "is",
    "are",
    "had",
    "has",
    "got",
    "went",
    "made",
    "did",
    "started",
    "began",
    "tried",
    "seemed",
]

GENERIC_EMOTIONS = [
    "sad",
    "angry",
    "happy",
    "scared",
    "nervous",
    "excited",
    "jealous",
    "guilty",
    "anxious",
    "lonely",
    "desperate",
    "furious",
    "terrified",
    "miserable",
    "hopeful",
    "confused",
    "relieved",
    "ashamed",
    "proud",
    "bitter",
    "defeated",
    "heartbroken",
    "devastated",
]

ABSTRACT_NOUNS = [
    "love",
    "loss",
    "grief",
    "memory",
    "truth",
    "beauty",
    "pain",
    "fear",
    "hope",
    "shame",
    "guilt",
    "silence",
    "darkness",
    "emptiness",
    "loneliness",
    "sadness",
    "anger",
    "happiness",
    "meaning",
    "closure",
]

STOP_WORDS = set(
    "a an and are as at be been but by for from had has have he her hers him his i if in is it its me my of on or our she so that the their them then there they this to was we were with you your".split()
)

SCENE_BREAK_RE = re.compile(r"(?:\n\s*(?:\*\s*\*\s*\*|#|##|---)\s*\n)+")
SENTENCE_RE = re.compile(r"(?<=[.!?])\s+")
WORD_RE = re.compile(r"\b[\w']+\b")
DIALOGUE_RE = re.compile(r"[\"']([^\"']{2,500})[\"']")


@dataclass
class Finding:
    label: str
    count: int
    examples: List[str] = field(default_factory=list)


@dataclass
class Metrics:
    word_count: int
    sentence_count: int
    paragraph_count: int
    scene_count: int
    dialogue_word_ratio: float
    avg_sentence_words: float
    sentence_cv: float
    avg_paragraph_words: float
    long_sentence_count: int
    very_short_sentence_count: int
    question_count: int
    exclamation_count: int
    em_dash_count: int


@dataclass
class StoryReport:
    metrics: Metrics
    findings: Dict[str, List[Finding]]
    repetition: Dict[str, List[Tuple[str, int]]]
    scene_notes: List[Dict[str, Any]]
    heuristic_scores: Dict[str, int]
    revision_priorities: List[str]
    editor_prompt: str


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def words(text: str) -> List[str]:
    return WORD_RE.findall(text)


def lower_words(text: str) -> List[str]:
    return [w.lower() for w in words(text)]


def split_sentences(text: str) -> List[str]:
    rough = SENTENCE_RE.split(text.strip())
    cleaned = []
    for item in rough:
        item = item.strip()
        if item:
            cleaned.append(item)
    return cleaned


def split_paragraphs(text: str) -> List[str]:
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def split_scenes(text: str) -> List[str]:
    scenes = [s.strip() for s in SCENE_BREAK_RE.split(text) if s.strip()]
    return scenes or [text.strip()]


def count_dialogue_words(text: str) -> int:
    total = 0
    for match in DIALOGUE_RE.finditer(text):
        total += len(words(match.group(1)))
    return total


def compute_metrics(text: str) -> Metrics:
    ws = words(text)
    sentences = split_sentences(text)
    paragraphs = split_paragraphs(text)
    scenes = split_scenes(text)
    sentence_lengths = [len(words(s)) for s in sentences if words(s)]
    paragraph_lengths = [len(words(p)) for p in paragraphs if words(p)]

    avg_sentence = mean(sentence_lengths) if sentence_lengths else 0.0
    sentence_cv = (pstdev(sentence_lengths) / avg_sentence) if len(sentence_lengths) > 1 and avg_sentence else 0.0
    avg_para = mean(paragraph_lengths) if paragraph_lengths else 0.0
    dialogue_ratio = count_dialogue_words(text) / len(ws) if ws else 0.0

    return Metrics(
        word_count=len(ws),
        sentence_count=len(sentences),
        paragraph_count=len(paragraphs),
        scene_count=len(scenes),
        dialogue_word_ratio=round(dialogue_ratio, 3),
        avg_sentence_words=round(avg_sentence, 2),
        sentence_cv=round(sentence_cv, 3),
        avg_paragraph_words=round(avg_para, 2),
        long_sentence_count=sum(1 for n in sentence_lengths if n >= 35),
        very_short_sentence_count=sum(1 for n in sentence_lengths if n <= 5),
        question_count=text.count("?"),
        exclamation_count=text.count("!"),
        em_dash_count=text.count("--") + text.count("—"),
    )


def pattern_findings(text: str, patterns: Sequence[str], label_prefix: str, max_examples: int = 5) -> List[Finding]:
    output: List[Finding] = []
    for pattern in patterns:
        matches = list(re.finditer(pattern, text, flags=re.IGNORECASE))
        if not matches:
            continue
        examples = []
        for m in matches[:max_examples]:
            start = max(0, m.start() - 55)
            end = min(len(text), m.end() + 55)
            snippet = re.sub(r"\s+", " ", text[start:end]).strip()
            examples.append(snippet)
        output.append(Finding(label=f"{label_prefix}: {pattern}", count=len(matches), examples=examples))
    return output


def word_findings(text: str, terms: Sequence[str], label_prefix: str, max_examples: int = 5) -> List[Finding]:
    output: List[Finding] = []
    text_lower = text.lower()
    for term in terms:
        pattern = r"\b" + re.escape(term.lower()) + r"\b"
        matches = list(re.finditer(pattern, text_lower))
        if not matches:
            continue
        examples = []
        for m in matches[:max_examples]:
            start = max(0, m.start() - 55)
            end = min(len(text), m.end() + 55)
            snippet = re.sub(r"\s+", " ", text[start:end]).strip()
            examples.append(snippet)
        output.append(Finding(label=f"{label_prefix}: {term}", count=len(matches), examples=examples))
    return output


def telling_findings(text: str) -> List[Finding]:
    emotion_alt = "|".join(re.escape(e) for e in GENERIC_EMOTIONS)
    patterns = [
        rf"\b(?:he|she|they|i|we|[A-Z][a-z]+)\s+(?:felt|was|were|seemed|looked|appeared)\s+(?:{emotion_alt})\b",
        rf"\b(?:{emotion_alt})ly\b",
    ]
    return pattern_findings(text, patterns, "possible_telling")


def ngrams(tokens: Sequence[str], n: int) -> Iterable[str]:
    for i in range(len(tokens) - n + 1):
        group = tokens[i : i + n]
        if any(t in STOP_WORDS for t in group):
            continue
        if all(len(t) <= 2 for t in group):
            continue
        yield " ".join(group)


def repetition_report(text: str, top_n: int = 15) -> Dict[str, List[Tuple[str, int]]]:
    toks = [t for t in lower_words(text) if t not in STOP_WORDS and len(t) > 2]
    unigram_counts = Counter(toks)
    bigram_counts = Counter(ngrams(lower_words(text), 2))
    trigram_counts = Counter(ngrams(lower_words(text), 3))

    repeated_words = [(k, v) for k, v in unigram_counts.most_common(top_n) if v >= 4]
    repeated_bigrams = [(k, v) for k, v in bigram_counts.most_common(top_n) if v >= 2]
    repeated_trigrams = [(k, v) for k, v in trigram_counts.most_common(top_n) if v >= 2]

    return {
        "words": repeated_words,
        "bigrams": repeated_bigrams,
        "trigrams": repeated_trigrams,
    }


def scene_notes(text: str) -> List[Dict[str, Any]]:
    scenes = split_scenes(text)
    notes = []
    for idx, scene in enumerate(scenes, start=1):
        scene_words = len(words(scene))
        sentences = split_sentences(scene)
        first = sentences[0] if sentences else scene[:160]
        last = sentences[-1] if sentences else scene[-160:]
        questions = scene.count("?")
        dialogue_ratio = count_dialogue_words(scene) / scene_words if scene_words else 0.0
        notes.append(
            {
                "scene": idx,
                "word_count": scene_words,
                "dialogue_word_ratio": round(dialogue_ratio, 3),
                "question_count": questions,
                "first_sentence": first[:240],
                "last_sentence": last[:240],
                "turn_check": "State what changes in this scene: knowledge, power, intimacy, danger, obligation, or moral position.",
            }
        )
    return notes


def heuristic_scores(metrics: Metrics, findings: Dict[str, List[Finding]], repetition: Dict[str, List[Tuple[str, int]]]) -> Dict[str, int]:
    """Return rough 1-5 signals. These are not literary judgments."""
    scores = {k: 3 for k in RUBRIC_CATEGORIES}

    ai_count = sum(f.count for f in findings.get("ai_tells", []))
    filler_count = sum(f.count for f in findings.get("filler", []))
    telling_count = sum(f.count for f in findings.get("telling", []))
    weak_verb_count = sum(f.count for f in findings.get("weak_verbs", []))
    filter_count = sum(f.count for f in findings.get("filters", []))
    abstract_count = sum(f.count for f in findings.get("abstract_nouns", []))

    if metrics.sentence_cv < 0.35 and metrics.sentence_count > 12:
        scores["sentence_energy"] -= 1
        scores["pacing"] -= 1
    if metrics.avg_sentence_words > 28:
        scores["precision"] -= 1
        scores["pacing"] -= 1
    if metrics.long_sentence_count > max(3, metrics.sentence_count * 0.2):
        scores["sentence_energy"] -= 1
    if ai_count + filler_count > 8:
        scores["voice"] -= 1
        scores["precision"] -= 1
    if telling_count > 4:
        scores["specificity"] -= 1
        scores["dialogue_subtext"] -= 1
    if weak_verb_count > max(20, metrics.word_count * 0.03):
        scores["precision"] -= 1
    if filter_count > max(8, metrics.word_count * 0.012):
        scores["pov"] -= 1
        scores["precision"] -= 1
    if abstract_count > max(12, metrics.word_count * 0.015):
        scores["specificity"] -= 1
        scores["resonance"] -= 1
    if len(repetition.get("bigrams", [])) + len(repetition.get("trigrams", [])) > 8:
        scores["pattern_variation"] -= 1
        scores["precision"] -= 1
    if metrics.dialogue_word_ratio < 0.03 and metrics.word_count > 1200:
        scores["dialogue_subtext"] -= 1
    if metrics.scene_count <= 1 and metrics.word_count > 2500:
        scores["scene_design"] -= 1
        scores["structure"] -= 1

    return {k: max(1, min(5, v)) for k, v in scores.items()}


def revision_priorities(metrics: Metrics, findings: Dict[str, List[Finding]], scores: Dict[str, int]) -> List[str]:
    priorities: List[str] = []

    weakest = sorted(scores.items(), key=lambda kv: (kv[1], kv[0]))[:5]
    weak_names = [name for name, score in weakest if score <= 2]

    if "scene_design" in weak_names or "structure" in weak_names:
        priorities.append("Map every scene turn. Cut, compress, or redesign any scene that does not change knowledge, power, danger, intimacy, obligation, or moral position.")
    if "pov" in weak_names:
        priorities.append("Reduce filtering and make perception more character-specific. The reader should experience the world through this consciousness, not through generic observation.")
    if "specificity" in weak_names:
        priorities.append("Replace abstract emotion and generic nouns with charged objects, exact actions, social details, and concrete consequences.")
    if "sentence_energy" in weak_names or metrics.sentence_cv < 0.35:
        priorities.append("Vary sentence length and rhythm. Use short sentences at turns and cut slack openings such as 'for a moment' and 'somehow.'")
    if "precision" in weak_names:
        priorities.append("Line edit for exact verbs, fewer weak verbs, fewer filter words, and less repeated phrasing.")

    ai_count = sum(f.count for f in findings.get("ai_tells", []))
    if ai_count:
        priorities.append("Rewrite AI-prose tells into specific behavior, image, subtext, or action under pressure.")

    if not priorities:
        priorities.append("Mechanical diagnostics show no dominant prose issue. Use editorial judgment: pressure, causality, moral complexity, and ending transformation.")

    return priorities[:6]


def create_editor_prompt(report: StoryReport) -> str:
    low = sorted(report.heuristic_scores.items(), key=lambda kv: (kv[1], kv[0]))[:8]
    low_text = ", ".join(f"{k}={v}" for k, v in low)
    priorities = "\n".join(f"- {p}" for p in report.revision_priorities)
    return f"""Use this diagnostic report as mechanical evidence, not as final judgment.

Reader-proxy task:
1. Identify what the reader knows, expects, and wants answered.
2. Distinguish productive mystery from confusion.
3. Name the best existing energy.
4. Name the main limiting factor.
5. Identify the highest-leverage revision.
6. Give specific cuts, additions, reorderings, and line edits.

Mechanical low-score signals: {low_text}

Priority signals:
{priorities}

Now evaluate the story with the full craft rubric and propose the next revision loop.
"""


def analyze_text(text: str) -> StoryReport:
    metrics = compute_metrics(text)
    findings: Dict[str, List[Finding]] = {
        "ai_tells": pattern_findings(text, AI_PROSE_TELLS, "ai_tell"),
        "filler": pattern_findings(text, FILLER_PHRASES, "filler"),
        "filters": word_findings(text, FILTER_WORDS, "filter_word"),
        "weak_verbs": word_findings(text, WEAK_VERBS, "weak_verb"),
        "abstract_nouns": word_findings(text, ABSTRACT_NOUNS, "abstract_noun"),
        "telling": telling_findings(text),
    }
    repetition = repetition_report(text)
    notes = scene_notes(text)
    scores = heuristic_scores(metrics, findings, repetition)

    placeholder = StoryReport(
        metrics=metrics,
        findings=findings,
        repetition=repetition,
        scene_notes=notes,
        heuristic_scores=scores,
        revision_priorities=[],
        editor_prompt="",
    )
    placeholder.revision_priorities = revision_priorities(metrics, findings, scores)
    placeholder.editor_prompt = create_editor_prompt(placeholder)
    return placeholder


def to_jsonable(report: StoryReport) -> Dict[str, Any]:
    return asdict(report)


def format_findings(findings: Dict[str, List[Finding]]) -> str:
    lines: List[str] = []
    for group, items in findings.items():
        if not items:
            continue
        lines.append(f"\n{group.upper()}")
        for item in items[:12]:
            lines.append(f"- {item.label}: {item.count}")
            for example in item.examples[:2]:
                lines.append(f"  example: {example}")
    if not lines:
        return "No major mechanical findings."
    return "\n".join(lines)


def format_report(report: StoryReport) -> str:
    m = report.metrics
    lines = [
        "# ReLoop Story Diagnostic Report",
        "",
        "## Metrics",
        f"- Word count: {m.word_count}",
        f"- Sentences: {m.sentence_count}",
        f"- Paragraphs: {m.paragraph_count}",
        f"- Scenes detected: {m.scene_count}",
        f"- Dialogue word ratio: {m.dialogue_word_ratio}",
        f"- Avg sentence words: {m.avg_sentence_words}",
        f"- Sentence variation CV: {m.sentence_cv}",
        f"- Avg paragraph words: {m.avg_paragraph_words}",
        f"- Long sentences: {m.long_sentence_count}",
        f"- Very short sentences: {m.very_short_sentence_count}",
        f"- Questions: {m.question_count}",
        f"- Exclamations: {m.exclamation_count}",
        f"- Em dashes/double hyphens: {m.em_dash_count}",
        "",
        "## Mechanical findings",
        format_findings(report.findings),
        "",
        "## Repetition",
        f"- Repeated words: {report.repetition.get('words', [])}",
        f"- Repeated bigrams: {report.repetition.get('bigrams', [])}",
        f"- Repeated trigrams: {report.repetition.get('trigrams', [])}",
        "",
        "## Heuristic scores",
    ]
    for name, score in sorted(report.heuristic_scores.items()):
        if score <= 3:
            lines.append(f"- {name}: {score}")
    lines.extend([
        "",
        "## Scene notes",
    ])
    for note in report.scene_notes:
        lines.append(f"- Scene {note['scene']} ({note['word_count']} words): first='{note['first_sentence']}' last='{note['last_sentence']}'")
        lines.append(f"  {note['turn_check']}")
    lines.extend([
        "",
        "## Revision priorities",
    ])
    for p in report.revision_priorities:
        lines.append(f"- {p}")
    lines.extend([
        "",
        "## Editor prompt",
        report.editor_prompt,
    ])
    return "\n".join(lines)


def compare_reports(before: StoryReport, after: StoryReport) -> Dict[str, Any]:
    def total_findings(r: StoryReport) -> int:
        return sum(item.count for group in r.findings.values() for item in group)

    before_low = {k: v for k, v in before.heuristic_scores.items() if v <= 2}
    after_low = {k: v for k, v in after.heuristic_scores.items() if v <= 2}
    return {
        "word_count_change": after.metrics.word_count - before.metrics.word_count,
        "sentence_cv_change": round(after.metrics.sentence_cv - before.metrics.sentence_cv, 3),
        "mechanical_finding_change": total_findings(after) - total_findings(before),
        "low_score_categories_before": before_low,
        "low_score_categories_after": after_low,
        "interpretation": "Use this as signal only. Keep the revision if reader pressure, causality, specificity, and ending resonance improve.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run mechanical diagnostics on a short-story draft.")
    parser.add_argument("path", type=Path, help="Path to .txt or .md story draft")
    parser.add_argument("--json", action="store_true", help="Print JSON instead of markdown report")
    parser.add_argument("--out", type=Path, help="Write JSON report to this path")
    args = parser.parse_args()

    text = read_text(args.path)
    report = analyze_text(text)
    data = to_jsonable(report)

    if args.out:
        args.out.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        print(format_report(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

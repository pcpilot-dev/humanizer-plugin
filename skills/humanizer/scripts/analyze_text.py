#!/usr/bin/env python3
"""Deterministic AI-pattern analyzer for the humanizer skill.

Zero external dependencies (Python 3 stdlib only).
Measures countable typographic, structural, syntactic, and lexical AI signals
according to references/HUMANIZER_RULES.md (v2.0) for German and English texts,
and outputs transparent findings plus semantic follow-up prompts for LLM review.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import statistics
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


GENRE_CAPS: dict[str, dict[str, int]] = {
    "informational": {"A": 15, "B": 20, "C": 35, "D": 30, "E": 0},
    "marketing": {"A": 15, "B": 20, "C": 35, "D": 30, "E": 0},
    "technical": {"A": 15, "B": 20, "C": 30, "D": 30, "E": 5},
    "personal": {"A": 15, "B": 20, "C": 30, "D": 30, "E": 5},
    "narrative": {"A": 10, "B": 10, "C": 20, "D": 15, "E": 45},
    "hybrid": {"A": 12, "B": 18, "C": 26, "D": 24, "E": 20},
}

MARKDOWN_ALLOWED_PLATFORMS = {"blog", "markdown", "technical", "docs"}
PLAINTEXT_PLATFORMS = {"instagram", "newsletter", "email", "plaintext", "linkedin"}

DE_STOPWORDS = {
    "der", "die", "das", "und", "ist", "ein", "eine", "nicht", "mit", "auf",
    "für", "von", "zu", "im", "den", "des", "sich", "auch", "es", "wir",
}
EN_STOPWORDS = {
    "the", "and", "is", "are", "that", "this", "with", "for", "from", "not",
    "have", "you", "they", "their", "about", "into", "more", "which", "your",
}


# --- Pattern definitions (DE + EN) ---

CHATBOT_LEFTOVER_PATTERNS = [
    r"(?im)^\s*(?:hier ist (?:dein|ihr|der|die|ein|eine)|gerne!?\s*(?:hier|ich habe)|natürlich!?\s*hier)",
    r"(?im)(?:lass mich wissen,\s*wenn|sag einfach bescheid,\s*wenn|wenn du möchtest,\s*kann ich)",
    r"(?im)^\s*(?:sure!?\s*here(?:'s| is)|certainly!?\s*here|here is (?:your|the) (?:revised|rewritten|updated))",
    r"(?im)(?:let me know if you(?:'d| would) like|feel free to ask if you need)",
]

TIER1_BUZZWORDS = [
    # German
    r"\brevolutionär\w*\b",
    r"\bbahnbrechend\w*\b",
    r"\beinzigartig\w*\b",
    r"\bgame[- ]?changer\w*\b",
    r"\bnahtlos\w*\b",
    r"\btransformativ\w*\b",
    r"\b(?:auf das |aufs )?nächst(?:e|es) level\b",
    r"\bseinesgleichen sucht\b",
    r"\bunübertroffen\w*\b",
    r"\bunvergleichlich\w*\b",
    r"\bcutting[- ]edge\b",
    r"\bnext[- ]level\b",
    r"\bstate[- ]of[- ]the[- ]art\b",
    r"\bbemerkenswert\w*\b",
    r"\berstaunlich\w*\b",
    # English
    r"\bdelve[sd]?\b",
    r"\bdelving\b",
    r"\btapestry\b",
    r"\bbeacon of\b",
    r"\btestament to\b",
    r"\bunleash\w*\b",
    r"\bembark on a journey\b",
    r"\bseamless(?:ly)?\b",
    r"\bgroundbreaking\b",
    r"\btransformative\b",
    r"\bever[- ]evolving\b",
]

TIER2_EXCESS_WORDS = [
    # German nouns
    r"\bherausforderung(?:en)?\b",
    r"\blandschaft(?:en)?\b",
    r"\bfundament(?:e|s|al\w*)?\b",
    r"\bbaustein(?:e|en)?\b",
    r"\bschlüsselrolle\b",
    r"\bmeilenstein(?:e|en)?\b",
    r"\bpotenzial(?:e|en)?\b",
    r"\bsynergie(?:n)?\b",
    r"\bkatalysator(?:en)?\b",
    r"\bgeflecht\b",
    r"\bbalanceakt\b",
    r"\bparadigmenwechsel\b",
    r"\bfacette(?:n)?\b",
    r"\bkernaspekt(?:e|en)?\b",
    r"\bwechselspiel\b",
    r"\brahmenbedingung(?:en)?\b",
    # German adjectives / adverbs
    r"\bganzheitlich\w*\b",
    r"\bmaßgeblich\w*\b",
    r"\btiefgreifend\w*\b",
    r"\bfacettenreich\w*\b",
    r"\bvielschichtig\w*\b",
    r"\bnachhaltig\w*\b",
    r"\bessen[tz]iell\w*\b",
    r"\bunabdingbar\w*\b",
    r"\bunverzichtbar\w*\b",
    r"\bentscheidend\w*\b",
    r"\bzentral(?:e|er|es|en)\b",
    r"\bgezielt(?:e|er|es|en)\b",
    r"\bnuanciert\w*\b",
    r"\blebendig\w*\b",
    r"\bkraftvoll\w*\b",
    r"\bzeitlos\w*\b",
    r"\bmühelos\w*\b",
    r"\bgreifbar\w*\b",
    r"\bdynamisch\w*\b",
    r"\bvielfältig\w*\b",
    r"\brobust\w*\b",
    r"\bauthentisch\w*\b",
    # German verbs
    r"\beintauchen\b",
    r"\bbeleuchte(?:n|t)\b",
    r"\bverweb(?:en|t)\b",
    r"\bentfessel(?:n|t)\b",
    r"\bmeister(?:n|t)\b",
    r"\bnavigier(?:en|t)\b",
    r"\bunterstreich(?:en|t)\b",
    r"\bwiderspiegel(?:n|t)\b",
    # English Tier 2
    r"\bholistic\b",
    r"\bpivotal\b",
    r"\bintricate\b",
    r"\bnuanced\b",
    r"\bmultifaceted\b",
    r"\blandscape\b",
    r"\bfoster(?:s|ed|ing)?\b",
    r"\bunderscore[sd]?\b",
    r"\bunderscoring\b",
    r"\bshowcase[sd]?\b",
    r"\bshowcasing\b",
    r"\bvibrant\b",
    r"\bleverag(?:e|ed|ing)\b",
    r"\bstreamlin(?:e|ed|ing)\b",
    r"\bcrucial\b",
    r"\bvital\b",
    r"\bcomprehensive\b",
    r"\bnavigat(?:e|ed|ing)\b",
    r"\bparadigm\b",
    r"\bsynerg(?:y|ies)\b",
]

CLICHE_PHRASES = [
    r"\bin der heutigen(?:,?\s+(?:sich schnell verändernden|schnelllebigen|digitalen|modernen))*\s+(?:welt|zeit)\b",
    r"\bim digitalen zeitalter\b",
    r"\bin einer welt,\s*in der\b",
    r"\bes ist kein geheimnis,\s*da[ssß]\b",
    r"\bes ist unbestreitbar,\s*da[ssß]\b",
    r"\bes ist wichtig(?:,\s*sich vor augen zu führen|\s+zu beachten|\s+zu verstehen)\b",
    r"\bstell(?:en sie| dir) vor\b",
    r"\b(?:tauchen wir ein|lassen sie uns eintauchen)\b",
    r"\bdas beste aus beiden welten\b",
    r"\b(?:mutig )?neue wege (?:zu )?gehen\b",
    r"\berzählt eine geschichte\b",
    r"\bsteht der kunde im mittelpunkt\b",
    r"\bhand in hand\b",
    r"\bder frühling steht vor der tür\b",
    r"\bblühendes \w*paradies\b",
    r"\bin (?:voll(?:em|er)|vollem) gange\b",
    r"\bgewinn(?:t|en) zunehmend an bedeutung\b",
    r"\b(?:eine|die) entscheidende rolle spiel(?:t|en)\b",
    r"\b(?:eine|die) zentrale rolle spiel(?:t|en)\b",
    r"\bauf (?:ein|das) neues level\b",
    r"\bals gelebte überzeugung\b",
    # English
    r"\bin today'?s (?:fast[- ]paced|digital|modern|ever[- ]changing) (?:world|landscape|era|age|\w+ landscape)\b",
    r"\bin a world where\b",
    r"\blet'?s dive (?:in|into)\b",
    r"\bit'?s (?:important|crucial|essential) to note(?: that)?\b",
    r"\bit'?s no secret that\b",
    r"\bbest of both worlds\b",
    r"\btells a story\b",
    r"\bplays a (?:crucial|pivotal|vital|key) role\b",
]

CONCLUSIO_PHRASES = [
    r"\bzusammenfassend lä[ssß]t sich sagen\b",
    r"\binsgesamt (?:wird deutlich|zeigt sich|lä[ssß]t sich)\b",
    r"\babschließend lä[ssß]t sich\b",
    r"\bletztendlich (?:zeigt sich|läuft es darauf hinaus|gilt)\b",
    r"\bfest steht:\b",
    r"\bes ist an der zeit\b",
    r"\bmit diesen tipps sind sie bestens gerüstet\b",
    r"\bwird es ihnen danken\b",
    r"\bwerde(?:n sie)? teil der veränderung\b",
    r"\bentdecke(?:n sie)? den unterschied\b",
    r"\büberzeugen sie sich selbst\b",
    r"\bwarum also nicht heute damit anfangen\?",
    # English
    r"\bin conclusion\b",
    r"\bto summarize\b",
    r"\ball in all,\b",
    r"\bultimately,\s+(?:it|we|the)\b",
    r"\bwhy not start today\?",
]

FORMAL_TRANSITIONS = [
    r"\bdarüber hinaus\b",
    r"\bdes weiteren\b",
    r"\bzusätzlich\b",
    r"\bzudem\b",
    r"\bnicht zuletzt\b",
    r"\bzunächst einmal\b",
    r"\bim nächsten schritt\b",
    r"\bschließlich\b",
    r"\bweiterhin\b",
    r"\bferner\b",
    # English
    r"\bfurthermore\b",
    r"\bmoreover\b",
    r"\badditionally\b",
    r"\bin addition,\b",
    r"\bconsequently\b",
    r"\bnevertheless\b",
]

CONTRAST_MIRRORS = [
    r"\bauf der einen seite\b.{1,250}\bauf der anderen seite\b",
    r"\beinerseits\b.{1,250}\bandererseits\b",
    r"\bdie wahrheit liegt(?: \w+)? in der mitte\b",
    r"\bon the one hand\b.{1,250}\bon the other hand\b",
]

NEGATIVE_PARALLELISM_PATTERNS = [
    r"\bnicht nur\b[^.!?\n]{2,90}\bsondern\b",
    r"\b(?:es )?geht nicht um\b[^.!?\n]{2,70}\bsondern\b",
    r"\bkein(?:e|en|em|er|es)?\s+\w+(?:\s+\w+){0,4}[,\s—–-]+sondern\b",
    r"\bnicht\s+(?:nur\s+)?(?:als|weil|der|die|das|um|im|in)\b[^.!?\n]{2,65}[,\s—–-]+sondern\b",
    r"\bweniger\s+\w+(?:\s+\w+){0,2},\s*mehr\s+\w+",
    # English
    r"\bnot (?:just|only)\b[^.!?\n]{2,75}\bbut(?: also)?\b",
    r"\bit'?s not (?:just )?about\b[^.!?\n]{2,65}[,;—–-]\s*it'?s(?: about)?\b",
    r"\bnot because\b[^.!?\n]{2,65}[,;—–-]\s*but because\b",
    r"\bless\s+\w+,\s*more\s+\w+",
]

PARTICIPIAL_TAILS = [
    r"\bund unterstreich(?:t|en) damit\b",
    r"\bwas (?:letztlich )?den grundstein\b",
    r"\bund schaff(?:t|en) damit raum für\b",
    r"\bund träg(?:t|en) maßgeblich dazu bei\b",
    r"\bwodurch deutlich wird\b",
    r"\bwobei deutlich wird\b",
    r"\bund stärk(?:t|en) damit\b",
    r"\bund förder(?:t|n) gleichzeitig\b",
    r"\bund spiegel(?:t|n) .{1,40} wider\b",
    r"\bein(?:e)? (?:stilles )?sinnbild für\b",
    r"\beine brücke in eine andere zeit\b",
    # English
    r",\s*(?:fostering|underscoring|highlighting|reflecting|showcasing|emphasizing|ensuring|paving the way for|serving as a testament to)\b",
]

STACCATO_HOOKS = [
    r"(?:^|[.!?\n]\s*)(?:das ergebnis|die wahrheit|der clou|die gute nachricht|und das beste daran|das beste daran|klingt vertraut|klingt bekannt|die realität|die antwort|mein fazit)\?",
    r"(?:^|[.!?\n]\s*)(?:spoiler|kurz gesagt|hand aufs herz|kurze antwort|klartext|fakt ist):",
    r"(?:^|[.!?\n]\s*)(?:the result|the catch|the truth|sound familiar|the bottom line|here'?s the kicker)\?",
    r"(?:^|[.!?\n]\s*)(?:spoiler|short answer|bottom line|hot take):",
]

FAKE_ORALITY_PATTERNS = [
    r"(?:^|[.!?\n]\s*)(?:ehrlich gesagt|ganz ehrlich|mal ehrlich|mal hand aufs herz|klingt komisch,\s*ist aber so|kurze antwort)\s*[:?!]",
    r"(?:^|[.!?\n]\s*)(?:spoiler)\s*:",
    r"(?:^|[.!?\n]\s*)(?:to be honest|honestly|let'?s be real|spoiler alert)\s*[:?!]",
]

HEDGING_PATTERNS = [
    r"\bmöglicherweise\b",
    r"\btendenziell\b",
    r"\bin gewisser weise\b",
    r"\bunter umständen\b",
    r"\bkönnte man sagen\b",
    r"\bscheint darauf hinzudeuten\b",
    r"\barguably\b",
    r"\bto some extent\b",
    r"\bpotentially\b",
]

PASSIVE_PATTERNS_DE = [
    r"\b(?:wird|werden|wurde|wurden)\b[^.!?\n]{1,50}\b(?:ge[a-zäöüß]+(?:t|en)|[a-zäöüß]+iert|verankert|verbessert|optimiert|erstellt|betrachtet)\b",
    r"\blä[ssß]t sich\b",
    r"\bempfiehlt es sich\b",
    r"\bwird deutlich\b",
]

COMMENTED_IMPERFECTION_PATTERNS = [
    r"\b(?:aber |und )?(?:gerade das|genau das|genau darin)\s+(?:machte|macht|lag|liegt)\b",
    r"\bmachte es (?:erst )?perfekt\b",
    r"\bthat'?s what made it perfect\b",
    r"\bmade it all the more (?:beautiful|special|perfect)\b",
]

LIST_COLON_PATTERNS = [
    r"(?:^|\n)[^\n]{5,90}:\s*\n\s*(?:[-*•✨🌿🚀💡🔥✅🎯]|\d+[.)]|\*\*)",
    r"\b(?:hier sind die|was unser\w* \w+ einzigartig macht|die vorteile sind vielfältig):",
]

ORDINAL_TRIAD = r"\berstens\b.{1,300}\bzweitens\b.{1,300}\bdrittens\b|\bfirstly\b.{1,300}\bsecondly\b.{1,300}\bthirdly\b"


@dataclass
class Finding:
    block: str
    rule: str
    label: str
    points: int
    count: int
    matches: list[str] = field(default_factory=list)
    note: str = ""


def detect_language(text: str) -> str:
    tokens = re.findall(r"[a-zäöüß]+", text.lower())
    de_hits = sum(1 for t in tokens if t in DE_STOPWORDS)
    en_hits = sum(1 for t in tokens if t in EN_STOPWORDS)
    if en_hits > de_hits * 1.3 and en_hits >= 3:
        return "en"
    return "de"


def split_paragraphs(text: str) -> list[str]:
    cleaned = text.strip()
    if not cleaned:
        return []
    return [p.strip() for p in re.split(r"\n\s*\n+", cleaned) if p.strip()]


def split_sentences(text: str) -> list[str]:
    # Protect common German abbreviations & decimals before splitting
    protected = re.sub(r"\b(z\.B|d\.h|u\.a|ca|bzw|usw|Nr|Abs|Dr|Prof|S|Std|Min|Mio|Mrd)\.", r"\1<DOT>", text)
    protected = re.sub(r"(\d)\.(\d)", r"\1<DOT>\2", protected)
    raw = re.split(r"(?<=[.!?])\s+|\n+", protected)
    sentences = []
    for s in raw:
        s = s.replace("<DOT>", ".").strip()
        if len(re.findall(r"\w+", s)) >= 2:
            sentences.append(s)
    return sentences


def find_all_snippets(text: str, patterns: list[str], flags: int = re.IGNORECASE | re.DOTALL) -> list[str]:
    """Find matches across patterns without double-counting overlapping spans."""
    raw_matches: list[tuple[int, int, str]] = []
    for pat in patterns:
        for m in re.finditer(pat, text, flags):
            snippet = re.sub(r"\s+", " ", m.group(0).strip())
            if len(snippet) > 80:
                snippet = snippet[:77] + "..."
            raw_matches.append((m.start(), m.end(), snippet))

    # Prefer earlier, then longer matches; drop any overlapping span
    raw_matches.sort(key=lambda item: (item[0], -(item[1] - item[0])))
    accepted_spans: list[tuple[int, int]] = []
    uniq: list[str] = []
    seen_text: set[str] = set()
    for start, end, snippet in raw_matches:
        if any(not (end <= s or start >= e) for s, e in accepted_spans):
            continue
        accepted_spans.append((start, end))
        key = snippet.lower()
        if key not in seen_text:
            seen_text.add(key)
            uniq.append(snippet)
    return uniq


def find_unique_pattern_hits(text: str, patterns: list[str], flags: int = re.IGNORECASE) -> list[str]:
    """Return at most one representative match per regex pattern (counts distinct stems)."""
    hits: list[str] = []
    for pat in patterns:
        m = re.search(pat, text, flags)
        if m:
            snippet = re.sub(r"\s+", " ", m.group(0).strip())
            hits.append(snippet)
    return hits


def find_consecutive_emoji_bullets(text: str) -> list[str]:
    """Only match runs of >=2 consecutive lines starting with decorative bullet emojis."""
    emoji_line_re = re.compile(r"^\s*[✨🌿🚀💡🔥✅🎯⚡📌👉🌟💼📈🧠🔹🔸▪️▫️➡️]\s+\S+")
    found: list[str] = []
    run: list[str] = []
    for line in text.splitlines():
        if emoji_line_re.match(line):
            run.append(line.strip())
        else:
            if len(run) >= 2:
                found.extend(run)
            run = []
    if len(run) >= 2:
        found.extend(run)
    return found


def count_bullet_triads(text: str) -> list[str]:
    lines = text.splitlines()
    bullet_re = re.compile(r"^\s*(?:[-*•–✨🌿🚀💡🔥✅🎯⚡📌👉🌟]|\d+[.)])\s+\S+")
    groups: list[list[str]] = []
    current: list[str] = []
    for line in lines:
        if bullet_re.match(line):
            current.append(line.strip())
        else:
            if current:
                groups.append(current)
                current = []
    if current:
        groups.append(current)

    triads = []
    for g in groups:
        if len(g) == 3:
            triads.append(" / ".join(item[:28] for item in g))
    return triads


def detect_genre(text: str, platform: str) -> str:
    lower = text.lower()
    if platform in {"instagram", "linkedin"}:
        return "marketing"
    if platform in {"technical", "docs"}:
        return "technical"
    if platform == "email":
        return "personal"

    # Narrative cues: dialogue quotes + past tense markers
    quotes = len(re.findall(r"[„\"»][^„\"«»]{3,120}[“\"«]", text))
    past_cues = len(re.findall(r"\b(?:sagte|flüsterte|fragte|sah|stand|saß|ging|lief|hielt|legte|lächelte|dachte|roch)\b", lower))
    if quotes >= 1 and past_cues >= 2:
        return "narrative"
    if past_cues >= 5:
        return "narrative"

    # Marketing cues
    cta_cues = len(re.findall(r"(?:#\w+|entdecke|jetzt testen|schaut vorbei|kollektion|rabatt|bestellen|update vorstellen|newsletter|community)", lower))
    if cta_cues >= 2:
        return "marketing"

    return "informational"


def analyze(text: str, genre: str = "auto", platform: str = "auto") -> dict[str, Any]:
    lang = detect_language(text)
    if genre == "auto":
        genre = detect_genre(text, platform)
    if genre not in GENRE_CAPS:
        genre = "informational"

    caps = GENRE_CAPS[genre]
    lexical_text = re.sub(r"(?:^|\s)#\w+", " ", text)
    words_list = re.findall(r"[A-Za-zÄÖÜäöüß0-9]+(?:[-'][A-Za-zÄÖÜäöüß0-9]+)*", lexical_text)
    word_count = len(words_list)
    paragraphs = split_paragraphs(text)
    sentences = split_sentences(text)

    sent_lengths = [len(re.findall(r"\w+", s)) for s in sentences]
    para_lengths = [len(re.findall(r"\w+", p)) for p in paragraphs]

    avg_sent_len = round(statistics.mean(sent_lengths), 1) if sent_lengths else 0.0
    sent_sd = round(statistics.stdev(sent_lengths), 1) if len(sent_lengths) >= 2 else 0.0
    sent_cv = round(sent_sd / avg_sent_len, 2) if avg_sent_len > 0 and len(sent_lengths) >= 2 else 0.0

    para_sd = round(statistics.stdev(para_lengths), 1) if len(para_lengths) >= 2 else 0.0
    single_sent_paras = sum(1 for p in paragraphs if len(split_sentences(p)) <= 1)
    single_sent_ratio = round(single_sent_paras / len(paragraphs), 2) if paragraphs else 0.0

    findings: list[Finding] = []
    warnings: list[str] = []

    # ==========================================================
    # BLOCK A: Typography & Formatting
    # ==========================================================
    em_dashes = re.findall(r"—", text)
    unspaced_em_dashes = re.findall(r"\w—\w", text)
    en_dashes = re.findall(r"\s–\s", text)
    total_dashes = len(em_dashes) + len(en_dashes)

    if total_dashes >= 2:
        # Scale by text length; 1 dash in human text is fine
        dash_rate = total_dashes / max(word_count, 100) * 300
        if len(em_dashes) >= 2 and word_count < 260:
            pts = min(10, 4 + (total_dashes - 1) * 3)
            findings.append(Finding("A", "§1.1", "Gedankenstrich-Häufung (Em/En-Dash)", pts, total_dashes,
                                    [f"{len(em_dashes)}× '—', {len(en_dashes)}× ' – ' ({word_count} Wörter)"]))
        elif dash_rate >= 2.2:
            pts = min(10, 4 + int(dash_rate))
            findings.append(Finding("A", "§1.1", "Gedankenstrich-Häufung (Em/En-Dash)", pts, total_dashes,
                                    [f"{len(em_dashes)}× '—', {len(en_dashes)}× ' – ' ({word_count} Wörter)"]))
    if lang == "de" and unspaced_em_dashes:
        findings.append(Finding("A", "§1.1", "Englischer Em-Dash ohne Leerzeichen im Deutschen", 4,
                                len(unspaced_em_dashes), unspaced_em_dashes[:4]))

    # Hidden unicode artifacts
    hidden_unicode = re.findall(r"[\u202f\u200b\ufeff]", text)
    if hidden_unicode:
        findings.append(Finding("A", "§1.2", "Versteckte Unicode-Artefakte (Copy-Paste)", 4,
                                len(hidden_unicode), [f"{len(hidden_unicode)}× U+202F/U+200B/BOM"]))

    # Chatbot leftovers
    leftovers = find_all_snippets(text, CHATBOT_LEFTOVER_PATTERNS, flags=re.IGNORECASE)
    if leftovers:
        findings.append(Finding("A", "§1.2", "Chatbot-Reste / Meta-Rahmung", 12, len(leftovers), leftovers[:3]))

    # Bold-colon lists (**Label:** explanation)
    bold_colon = re.findall(r"(?m)^\s*(?:[-*•]|\d+[.)])?\s*\*\*[^*\n]{2,55}:\*\*\s+\S+", text)
    if len(bold_colon) >= 2:
        pts = 6 if len(bold_colon) == 2 else 10
        findings.append(Finding("A", "§1.2", "Fett-Doppelpunkt-Listenmuster (**Label:** ...)", pts,
                                len(bold_colon), [b.strip()[:60] for b in bold_colon[:4]]))

    # Emoji bullets (consecutive runs of >=2)
    emoji_bullets = find_consecutive_emoji_bullets(text)
    if len(emoji_bullets) >= 2:
        findings.append(Finding("A", "§1.2", "Emoji-Aufzählungszeichen", 6, len(emoji_bullets),
                                [e.strip()[:50] for e in emoji_bullets[:4]]))

    # Raw markdown in plaintext/marketing/personal contexts
    raw_md = re.findall(r"\*\*[^*\n]{2,60}\*\*|^#{1,4}\s+\S+", text, flags=re.MULTILINE)
    md_allowed = (platform in MARKDOWN_ALLOWED_PLATFORMS) or (platform == "auto" and genre == "technical")
    if raw_md and not md_allowed and len(bold_colon) < 2:
        findings.append(Finding("A", "§1.2", "Markdown-Artefakte im Fließtext", 6, len(raw_md), raw_md[:4]))

    # ==========================================================
    # BLOCK B: Structure & Rhythm
    # ==========================================================
    bullet_triads = count_bullet_triads(text)
    ordinal_triads = find_all_snippets(text, [ORDINAL_TRIAD])
    triad_count = len(bullet_triads) + len(ordinal_triads)
    if triad_count >= 1:
        # In technical docs, a single 3-item bullet list can be normal unless ordinal/repeated
        if genre == "technical" and triad_count == 1 and not ordinal_triads:
            warnings.append("1 Dreier-Aufzählung im Technical-Genre (nicht bestraft, kurz prüfen).")
        else:
            pts = 8 if triad_count == 1 else 14
            findings.append(Finding("B", "§2.1", "Dreier-Schema (3er-Liste / Erstens-Zweitens-Drittens)",
                                    pts, triad_count, (bullet_triads + ordinal_triads)[:3]))

    # Sentence-length burstiness (only >= 6 sentences)
    if len(sent_lengths) >= 6 and sent_cv < 0.28:
        pts = 8 if sent_cv < 0.22 else 5
        findings.append(Finding("B", "§2.2", "Niedrige Satzlängen-Burstiness (gleichförmiger Takt)", pts, 1,
                                [f"CV={sent_cv} (Ø {avg_sent_len} W., SD {sent_sd}, {len(sent_lengths)} Sätze)"]))

    # Paragraph-length uniformity (only >= 3 substantial paragraphs)
    if len(para_lengths) >= 3 and statistics.mean(para_lengths) >= 22 and para_sd < 9.5:
        pts = 7 if para_sd < 6.0 else 4
        findings.append(Finding("B", "§2.2", "Gleichförmige Absatzlängen", pts, 1,
                                [f"SD={para_sd} W. über {len(para_lengths)} Absätze ({para_lengths})"]))

    # LinkedIn Broetry (excessive 1-sentence paragraphs)
    if (
        len(paragraphs) >= 5
        and single_sent_ratio >= 0.70
        and genre in {"marketing", "informational", "hybrid"}
    ):
        findings.append(Finding("B", "§2.2", "LinkedIn-Broetry (Stakkato-Ein-Satz-Absätze)", 8,
                                single_sent_paras,
                                [f"{single_sent_paras}/{len(paragraphs)} Absätze sind Ein-Satz-Absätze ({int(single_sent_ratio*100)}%)"]))

    # Formal transition clustering
    transitions = find_all_snippets(text, FORMAL_TRANSITIONS)
    if len(transitions) >= 2:
        trans_rate = len(transitions) / max(word_count, 120) * 250
        if trans_rate >= 1.8:
            pts = min(12, 4 + len(transitions) * 2)
            findings.append(Finding("B", "§2.4", "Formelhafte Übergangswörter", pts, len(transitions), transitions[:5]))

    # Contrast mirror ("Auf der einen Seite ... auf der anderen Seite")
    mirrors = find_all_snippets(text, CONTRAST_MIRRORS)
    if mirrors:
        findings.append(Finding("B", "§2.3", "Harmonie-/Spiegel-Übergang (Einerseits/Andererseits)", 8,
                                len(mirrors), mirrors[:2]))

    # Announcement colon before lists
    list_colons = find_all_snippets(text, LIST_COLON_PATTERNS, flags=re.IGNORECASE)
    if list_colons and genre != "technical":
        findings.append(Finding("B", "§2.4", "Ankündigungs-Doppelpunkt vor Liste", 4,
                                len(list_colons), list_colons[:2]))

    # ==========================================================
    # BLOCK C: Syntax & Rhetoric (2025/2026)
    # ==========================================================
    neg_par = find_all_snippets(text, NEGATIVE_PARALLELISM_PATTERNS, flags=re.IGNORECASE)
    if neg_par:
        if len(neg_par) == 1 and word_count >= 140:
            pts = 5
        else:
            pts = min(16, 6 + (len(neg_par) - 1) * 5)
        findings.append(Finding("C", "§3.1", "Negativer Parallelismus (Nicht X, sondern Y)", pts,
                                len(neg_par), neg_par[:4]))

    part_tails = find_all_snippets(text, PARTICIPIAL_TAILS, flags=re.IGNORECASE)
    if part_tails:
        pts = min(14, 6 + (len(part_tails) - 1) * 4)
        findings.append(Finding("C", "§3.2", "Bedeutungsschwangere Partizipial-/Nebensatz-Schwänze", pts,
                                len(part_tails), part_tails[:4]))

    hooks = find_all_snippets(text, STACCATO_HOOKS, flags=re.IGNORECASE)
    if hooks:
        pts = min(14, 6 + (len(hooks) - 1) * 4)
        findings.append(Finding("C", "§3.3", "Stakkato-Dramaturgie / Pseudo-Hooks", pts,
                                len(hooks), hooks[:4]))

    # Repeated sentence starts (>= 3 consecutive identical first words)
    first_words = [re.findall(r"[A-Za-zÄÖÜäöüß]+", s)[0].lower() for s in sentences if re.findall(r"[A-Za-zÄÖÜäöüß]+", s)]
    max_run = 1
    run = 1
    run_word = ""
    for i in range(1, len(first_words)):
        if first_words[i] == first_words[i - 1]:
            run += 1
            if run > max_run:
                max_run = run
                run_word = first_words[i]
        else:
            run = 1
    if max_run >= 3:
        findings.append(Finding("C", "§3.4", "Gleichförmige Satzanfänge (≥3 in Folge)", 6, max_run,
                                [f"{max_run}× hintereinander '{run_word}...'"]))

    # Passive voice density (DE)
    if lang == "de":
        passives = find_all_snippets(text, PASSIVE_PATTERNS_DE, flags=re.IGNORECASE)
        passive_rate = len(passives) / max(word_count, 100) * 200
        if len(passives) >= 3 and passive_rate >= 2.8:
            pts = 3 if genre == "technical" else min(8, 3 + len(passives))
            findings.append(Finding("C", "§3.4", "Passiv-Häufung", pts, len(passives), passives[:4]))

    # ==========================================================
    # BLOCK D: Lexical & Clichés (hashtag-stripped, unique Tier-2 stems)
    # ==========================================================
    tier1 = find_all_snippets(lexical_text, TIER1_BUZZWORDS, flags=re.IGNORECASE)
    if tier1:
        pts = min(20, 7 + (len(tier1) - 1) * 4)
        findings.append(Finding("D", "§4.1", "Tier-1 KI-Buzzwords / Übertreibungen", pts, len(tier1), tier1[:6]))

    tier2 = find_unique_pattern_hits(lexical_text, TIER2_EXCESS_WORDS, flags=re.IGNORECASE)
    tier2_rate = len(tier2) / max(word_count, 100) * 250
    if (len(tier2) >= 2 and word_count < 160) or (len(tier2) >= 3 and tier2_rate >= 2.8):
        pts = min(16, 4 + (len(tier2) - 1) * 3)
        findings.append(Finding("D", "§4.2", "Tier-2 KI-Überschusswörter (Häufung versch. Stämme)", pts, len(tier2), tier2[:8]))
    elif len(tier2) >= 1:
        warnings.append(f"Einzelne Tier-2-Wörter ({', '.join(tier2[:4])}) — einzeln unkritisch, nur bei Häufung problematisch.")

    cliches = find_all_snippets(lexical_text, CLICHE_PHRASES, flags=re.IGNORECASE)
    if cliches:
        pts = min(20, 8 + (len(cliches) - 1) * 5)
        findings.append(Finding("D", "§4.4", "Leere KI-Floskeln & Einstiegs-Klischees", pts, len(cliches), cliches[:5]))

    conclusios = find_all_snippets(lexical_text, CONCLUSIO_PHRASES, flags=re.IGNORECASE)
    if conclusios:
        pts = min(15, 8 + (len(conclusios) - 1) * 4)
        findings.append(Finding("D", "§4.4", "Conclusio-Zwang / Formelhafter Abschluss", pts, len(conclusios), conclusios[:4]))

    hedges = find_all_snippets(lexical_text, HEDGING_PATTERNS, flags=re.IGNORECASE)
    if len(hedges) >= 2 and (len(hedges) / max(word_count, 100) * 150) >= 1.8:
        pts = 3 if genre == "technical" else 5
        findings.append(Finding("D", "§4.3", "Hedging-Häufung (ggf. Wissenschafts-Ausnahme prüfen!)", pts,
                                len(hedges), hedges[:4]))

    # Fake orality / overcorrection (§6.2)
    fake_oral = find_all_snippets(text, FAKE_ORALITY_PATTERNS, flags=re.IGNORECASE)
    if fake_oral:
        # 1 "Ehrlich gesagt:" in a genuine science article (like H4) is harmless; >=2 or with broetry/hooks is suspicious
        if len(fake_oral) >= 2 or (len(fake_oral) == 1 and (hooks or single_sent_ratio >= 0.65)):
            pts = min(10, 4 + len(fake_oral) * 3)
            findings.append(Finding("D", "§6.2", "Fake-Mündlichkeit / Humanizer-Überkorrektur", pts,
                                    len(fake_oral), fake_oral[:4]))
        else:
            warnings.append(f"1 potenzieller Mündlichkeits-Marker ({fake_oral[0]}) — prüfen, ob echt oder aufgesetzt.")

    # ==========================================================
    # BLOCK E: Deterministic Narrative cues (§5.7)
    # ==========================================================
    comm_imp = find_all_snippets(text, COMMENTED_IMPERFECTION_PATTERNS, flags=re.IGNORECASE)
    if comm_imp:
        block_target = "E" if caps["E"] > 0 else "D"
        findings.append(Finding(block_target, "§5.7", "Kommentierte Imperfektion", 10, len(comm_imp), comm_imp[:3]))

    # ==========================================================
    # Aggregate with genre caps
    # ==========================================================
    block_raw = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0}
    for f in findings:
        block_raw[f.block] += f.points

    block_capped = {k: min(caps[k], v) for k, v in block_raw.items()}
    det_malus = min(100, sum(block_capped.values()))

    semantic_checklist = [
        "§2.3 Spiegelstruktur & Harmonie-Reflex (Intro → Punkte → Fazit ohne echte Kante?)",
        "§3.5 Synonyme-Rotation (krampfhafte Wechsel wie Tool → Lösung → Plattform?)",
        "§4.4 Ungelistete leere Metaphern oder redundante Einleitung?",
        "§6 Positiv-Muster prüfen (Spezifik, Haltung, echte Mündlichkeit, Rauschen): 0 Muster bei ≥80 Wörtern → +10% KI-Score; echte Muster → bis −15% Rabatt.",
    ]
    if genre in {"narrative", "hybrid"}:
        semantic_checklist.insert(
            0,
            "§5.1–§5.6 Narrative KI-Muster (Symbol-Überfrachtung, perfekter Dialog, Storyboard-Beats, Über-Kalibrierung, sentimentaler Schluss, fehlendes Rauschen) — bis Cap "
            f"{caps['E']} Pkt.!"
        )
    if genre in {"informational", "technical"} and hedges:
        semantic_checklist.append("§4.3 Genre-Ausnahme: Ist das Hedging fachlich/wissenschaftlich begründet? Falls ja, Malus abziehen.")

    return {
        "language": lang,
        "genre": genre,
        "platform": platform,
        "metrics": {
            "words": word_count,
            "sentences": len(sent_lengths),
            "paragraphs": len(para_lengths),
            "avg_sentence_words": avg_sent_len,
            "sentence_len_sd": sent_sd,
            "sentence_len_cv": sent_cv,
            "paragraph_len_sd": para_sd,
            "single_sentence_para_ratio": single_sent_ratio,
            "em_dashes": len(em_dashes),
            "en_dashes": len(en_dashes),
        },
        "block_scores": {
            k: {"raw": block_raw[k], "capped": block_capped[k], "cap": caps[k]}
            for k in ("A", "B", "C", "D", "E")
        },
        "deterministic_malus": det_malus,
        "findings": [
            {
                "block": f.block,
                "rule": f.rule,
                "label": f.label,
                "points": f.points,
                "count": f.count,
                "matches": f.matches,
            }
            for f in findings
        ],
        "warnings": warnings,
        "semantic_checklist": semantic_checklist,
    }


def format_markdown(result: dict[str, Any]) -> str:
    m = result["metrics"]
    lines = [
        "### Deterministischer KI-Vorab-Scan (`analyze_text.py`)",
        f"- **Sprache:** {result['language'].upper()} | **Genre:** {result['genre']} | **Plattform:** {result['platform']}",
        f"- **Metriken:** {m['words']} Wörter, {m['sentences']} Sätze (Ø {m['avg_sentence_words']} W., Burstiness CV={m['sentence_len_cv']}), "
        f"{m['paragraphs']} Absätze (SD={m['paragraph_len_sd']} W., Ein-Satz-Quote={int(m['single_sentence_para_ratio']*100)}%)",
        f"- **Deterministischer Roh-Malus:** **{result['deterministic_malus']} / 100** *(vor semantischer Prüfung & §6 Positiv-Bonus/Abwesenheit)*",
        "",
    ]

    if result["findings"]:
        lines.append("| Block | Regel | Befund | Treffer | Pkt. | Beispiele |")
        lines.append("|---|---|---|---:|---:|---|")
        for f in result["findings"]:
            ex = "; ".join(f["matches"][:3]).replace("|", "\\|")
            lines.append(f"| {f['block']} | {f['rule']} | {f['label']} | {f['count']} | +{f['points']} | {ex} |")
    else:
        lines.append("✅ Keine deterministischen KI-Marker gefunden.")

    if result["warnings"]:
        lines.append("")
        lines.append("**Hinweise:**")
        for w in result["warnings"]:
            lines.append(f"- {w}")

    lines.append("")
    lines.append("**Offene semantische Prüfung (LLM-Schritt):**")
    for item in result["semantic_checklist"]:
        lines.append(f"- [ ] {item}")

    return "\n".join(lines)


def run_calibration(suite_path: Path) -> int:
    content = suite_path.read_text(encoding="utf-8")
    sections = re.split(r"(?m)^###\s+", content)
    genre_map = {
        "informational": "informational",
        "narrativ": "narrative",
        "narrative": "narrative",
        "marketing": "marketing",
        "technical": "technical",
        "fach": "technical",
        "personal": "personal",
        "persönlich": "personal",
        "hybrid": "hybrid",
    }

    rows = []
    for sec in sections[1:]:
        header = sec.splitlines()[0].strip()
        m_id = re.match(r"^([HK]\d+)\s*[—–-]\s*(.+)$", header)
        if not m_id:
            continue
        item_id, title = m_id.group(1), m_id.group(2)
        m_genre = re.search(r"\*\*Genre:\*\*\s*([A-Za-zÄÖÜäöüß/-]+)", sec)
        raw_genre = m_genre.group(1).lower().split("/")[0] if m_genre else "informational"
        genre = genre_map.get(raw_genre, "informational")

        quote_lines = []
        for line in sec.splitlines():
            if line.startswith(">"):
                quote_lines.append(line[1:].lstrip(" "))
            elif quote_lines and line.strip() == "":
                break
        sample_text = "\n".join(quote_lines).strip()
        if not sample_text:
            continue

        res = analyze(sample_text, genre=genre)
        top_hits = ", ".join(f"{f['rule']}({f['points']})" for f in res["findings"][:4]) or "—"
        rows.append((item_id, genre, res["metrics"]["words"], res["deterministic_malus"], top_hits, title))

    print("| ID | Genre | Wörter | Det.-Malus | Top-Marker | Titel |")
    print("|---|---|---:|---:|---|---|")
    h_scores = []
    k_non_narr = []
    k_narr = []
    for item_id, genre, words, score, hits, title in rows:
        print(f"| {item_id} | {genre} | {words} | {score}% | {hits} | {title} |")
        if item_id.startswith("H"):
            h_scores.append(score)
        elif genre == "narrative":
            k_narr.append(score)
        else:
            k_non_narr.append(score)

    print("")
    if h_scores:
        print(f"Menschliche Texte (n={len(h_scores)}): Ø {statistics.mean(h_scores):.1f}% | Max {max(h_scores)}%")
    if k_non_narr:
        print(f"KI-Texte non-narrativ (n={len(k_non_narr)}): Ø {statistics.mean(k_non_narr):.1f}% | Min {min(k_non_narr)}%")
    if k_narr:
        print(f"KI-Texte narrativ (n={len(k_narr)}): Ø {statistics.mean(k_narr):.1f}% (zzgl. semantischer §5-Anteil bis +45%)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic AI-pattern analyzer for the humanizer skill.")
    parser.add_argument("--file", type=Path, help="Path to text file to analyze")
    parser.add_argument("--text", type=str, help="Inline text to analyze")
    parser.add_argument("--genre", default="auto", choices=["auto", *GENRE_CAPS.keys()], help="Text genre")
    parser.add_argument("--platform", default="auto", help="Target platform (auto, instagram, linkedin, newsletter, email, blog, technical, plaintext)")
    parser.add_argument("--format", default="markdown", choices=["markdown", "json"], help="Output format")
    parser.add_argument("--calibrate", type=Path, help="Run deterministic benchmark on a CALIBRATION_SUITE.md file")
    args = parser.parse_args()

    if args.calibrate:
        return run_calibration(args.calibrate)

    if args.file:
        text = args.file.read_text(encoding="utf-8")
    elif args.text is not None:
        text = args.text
    else:
        text = sys.stdin.read()

    if not text.strip():
        print("Error: Empty input text.", file=sys.stderr)
        return 1

    result = analyze(text, genre=args.genre, platform=args.platform)
    if args.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(format_markdown(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

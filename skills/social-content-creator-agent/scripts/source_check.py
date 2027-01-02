#!/usr/bin/env python3
"""Find what a draft says that your notes do not: numbers, names, quotes and big claims. Read-only, no network.

Usage: source_check.py DRAFT --notes NOTES [NOTES ...]

DRAFT and NOTES are plain text or Markdown files. NOTES are your own words: the interview answers, the article, the customer's
message. Every number, every name inside a sentence and every quote of three words or more in the draft is looked up in the notes.
Claim words such as first, only, always or "studies show" are named when the notes do not use them. Links are skipped.
"Found" means your notes say it too. It does not mean your notes are right.
A name at the start of a sentence is only seen when a second capital follows it: read those yourself.
Exit 0 when everything was found, 1 when something was not, 2 when a file cannot be used.
"""
import argparse
import re
import sys

URL = re.compile(r"https?://\S+|\b(?:[a-z0-9-]+\.)+(?:com|org|net|io|dev|ai|co|app)(?:/\S*)?", re.I)
UNITS = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = {w: 10 * n for n, w in enumerate("twenty thirty forty fifty sixty seventy eighty ninety".split(), 2)}
WORDS = {**{w: n for n, w in enumerate(UNITS)}, **TENS, "half": 0.5, "twice": 2, "double": 2, "dozen": 12, "hundred": 100,
         "thousand": 1000}
NUMBER = re.compile(r"(?<![\w.])\d+(?:[,. ]\d{3})*(?:\.\d+)?(?!\d)")
WORD_NUMBER = re.compile(r"\b(?:(" + "|".join(TENS) + r")[- ](" + "|".join(UNITS[1:10]) + r")|(" + "|".join(WORDS) + r"))\b", re.I)
SCALE = {"hundred": 100, "thousand": 1000}
COMPOUND = re.compile(r"(?<![\w.])(\d+(?:\.\d+)?|a|(?:" + "|".join(TENS) + r")[- ](?:" + "|".join(UNITS[1:10]) + r")|"
                      + "|".join(sorted(set(UNITS[1:]) | set(TENS), key=len, reverse=True)) + r")[- ](hundred|thousand)\b", re.I)
QUOTE = re.compile("[" + chr(0x201C) + '"]([^' + chr(0x201C) + chr(0x201D) + '"]+)[' + chr(0x201D) + '"]')
NAME = re.compile(r"[^\W\d_][\w'&-]*")
CLAIMS = ["the first", "the only", "the best", "the fastest", "the most", "number one", "always", "never", "nobody", "everyone", "every single",
          "guarantee", "guaranteed", "proven", "studies show", "research shows", "experts", "most people", "most founders", "most teams"]
PLAIN = {"i", "i'm", "i'd", "i'll", "i've", "ok", "pdf", "faq", "ps"}


def tidy(text):
    return " ".join(text.replace(chr(0x2019), "'").replace(chr(0x2018), "'").split())


def numbers(text):
    """[(as written, value)]. 1,234.50 and 1234.5 are the same, so are 3 and three, 200 and two hundred.
    'one' is too common to be checked."""
    found, taken = [], []
    for m in COMPOUND.finditer(text):
        base = m.group(1).lower()
        if base == "a":
            value = 1
        elif base[0].isdigit():
            value = float(base)
        else:
            value = [WORDS.get(w) for w in re.split(r"[- ]", base)]
            value = sum(value) if None not in value else None
        if value is not None:
            found.append((m.group(0), float(value * SCALE[m.group(2).lower()])))
            taken.append(m.span())

    def free(m):
        return not any(a <= m.start() < b for a, b in taken)

    for m in filter(free, NUMBER.finditer(text)):
        raw = m.group(0)
        plain = re.sub(r"[, ](?=\d{3})", "", raw)
        found.append((raw, float(plain) if plain.count(".") < 2 else float(plain.replace(".", ""))))
    for m in filter(free, WORD_NUMBER.finditer(text)):
        value = TENS[m.group(1).lower()] + UNITS.index(m.group(2).lower()) if m.group(1) else WORDS[m.group(3).lower()]
        if value != 1:
            found.append((m.group(0), float(value)))
    return found


def names(line):
    """Capitalised words that are not simply the start of a sentence."""
    out = []
    for sentence in re.split(r"(?<=[.!?:])\s+|^[-*>\s\"" + chr(0x201C) + r"]+", line):
        words = list(NAME.finditer(sentence or ""))
        run = []
        for n, w in enumerate(words):
            t = w.group(0)
            capital = t[0].isupper() and t.lower() not in PLAIN
            joined = bool(run) and sentence[run[-1].end():w.start()] == " "
            if capital and (joined or not run):
                run.append(w)
                continue
            _close(run, words, out)
            run = [w] if capital else []
        _close(run, words, out)
    return out


def _close(run, words, out):
    if run and not (run[0] is words[0] and len(run) == 1):
        out.append(" ".join(w.group(0) for w in run))


def check(draft, notes):
    """(problems as (line, kind, text), how many of each were looked up)."""
    base = tidy(URL.sub(" ", notes)).lower()
    known = {v for _, v in numbers(base)}
    base_words = {w[:-2] if w.endswith("'s") else w for w in re.findall(r"[^\W_][\w'&-]*", base)}
    problems, looked = [], {"number": 0, "name": 0, "quote": 0}
    for n, raw in enumerate(draft.splitlines(), 1):
        line = tidy(URL.sub(" ", raw))
        body = re.sub(r"^\s*(?:\d+[.)/](?:\d+)?\s|#+\s|---$)", "", line)       # list numbers and 2/5 are not facts
        for text, value in numbers(body):
            looked["number"] += 1
            if value not in known:
                problems.append((n, "number", text))
        for m in QUOTE.finditer(body):
            words = m.group(1).strip(" .,!?")
            if len(words.split()) >= 3:
                looked["quote"] += 1
                if words.lower() not in base:
                    problems.append((n, "quote", words))
        for name in names(QUOTE.sub(" ", body)):
            looked["name"] += 1
            parts = [p.lower()[:-2] if p.lower().endswith("'s") else p.lower() for p in name.split()]
            if any(p not in base_words for p in parts):
                problems.append((n, "name", name))
        for claim in CLAIMS:
            if re.search(r"\b" + claim + r"\b", body, re.I) and claim not in base:
                problems.append((n, "claim", claim))
    return problems, looked


def read(path):
    try:
        with open(path, encoding="utf-8-sig") as fh:
            text = fh.read()
    except (OSError, UnicodeDecodeError) as e:
        raise ValueError(f"cannot read {path}: {getattr(e, 'strerror', None) or 'not plain UTF-8 text'}") from None
    if not text.strip():
        raise ValueError(f"{path} is empty, nothing was checked")
    return text


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("draft")
    ap.add_argument("--notes", nargs="+", required=True)
    a = ap.parse_args(argv)
    try:
        problems, looked = check(read(a.draft), "\n".join(read(p) for p in a.notes))
    except ValueError as e:
        print(f"source_check: {e}", file=sys.stderr)
        return 2
    for line, kind, text in problems:
        print(f"line {line}: {kind} not in your notes: {text}")
    print(f"looked up {looked['number']} number(s), {looked['name']} name(s), {looked['quote']} quote(s): "
          f"{len(problems)} thing(s) without a source")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

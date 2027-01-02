#!/usr/bin/env python3
"""Count social post characters the way platforms do. Read-only, standard library only.

  python3 -I count_chars.py x FILE [FILE ...]          X posts: URLs count as 23, wide characters as 2
  python3 -I count_chars.py linkedin FILE [--cut 210]  flags a hook that runs past the "see more" cut

A file may hold several X posts separated by a line with only ---. Use - to read standard input.
House punctuation style is checked too: em dashes and a possible serial (Oxford) comma are printed as STYLE lines.
Use --long-dash allow or --serial-comma off to drop a rule (shared profile keys long_dash and serial_comma). STYLE
lines are warnings for a person to review. They never change the exit code.
The LinkedIn hook is the text before the first blank line, at most its first three lines.
Exit codes: 0 all within limits, 1 a post is over a limit, 2 usage error or a file that is unreadable or empty.
"""
import argparse
import re
import sys

URL = re.compile(r"https?://\S+|\b(?:[a-z0-9-]+\.)+(?:com|org|net|io|dev|ai|co|app)(?:/\S*)?", re.I)
X_LIMIT = 280
URL_WEIGHT = 23
# Ranges that count as 1 on X (twitter-text v3 weighting). Everything else, emoji included, counts as 2.
LIGHT = ((0x0000, 0x10FF), (0x2000, 0x200D), (0x2010, 0x201F), (0x2032, 0x2037))


PUNCTUATION_RULES = ("em-dash", "serial-comma")
EM_DASH = re.compile("\u2014")
# Two short list items, each followed by a comma, then "and" or "or". A heuristic: each hit is a "possible" one.
SERIAL = re.compile(r"(?:^|[\s(])[^\s,.;:!?]+(?: [^\s,.;:!?]+)?, [^\s,.;:!?]+(?: [^\s,.;:!?]+)?, (?:and|or) ", re.I)


def punctuation_hits(text: str, off=()):
    """Return house-style notes for one post. Rules named in `off` are skipped."""
    hits = []
    if "em-dash" not in off and EM_DASH.search(text):
        hits.append(f"em dash used {len(EM_DASH.findall(text))} time(s): use a full stop, comma or colon")
    if "serial-comma" not in off:
        for m in SERIAL.finditer(text):
            hits.append("possible serial comma: '" + m.group(0).strip() + "...'")
    return hits


def parse_off(long_dash: str = "flag", serial_comma: str = "flag"):
    """Turn the two shared switches (long_dash: flag or allow, serial_comma: flag or off) into the rules to skip."""
    ld, sc = (long_dash or "flag").strip().lower(), (serial_comma or "flag").strip().lower()
    if ld not in ("flag", "allow"):
        raise ValueError("--long-dash must be flag or allow")
    if sc not in ("flag", "off"):
        raise ValueError("--serial-comma must be flag or off")
    return {name for name, skip in (("em-dash", ld == "allow"), ("serial-comma", sc == "off")) if skip}


def char_weight(ch: str) -> int:
    cp = ord(ch)
    return 1 if any(lo <= cp <= hi for lo, hi in LIGHT) else 2


def x_length(text: str) -> int:
    text = text.strip("\n")
    total, pos = 0, 0
    for m in URL.finditer(text):
        total += sum(char_weight(c) for c in text[pos:m.start()]) + URL_WEIGHT
        pos = m.end()
    return total + sum(char_weight(c) for c in text[pos:])


def split_posts(text: str):
    parts = re.split(r"^\s*---\s*$", text, flags=re.M)
    return [p.strip("\n") for p in parts if p.strip()]


def linkedin_hook(text: str, cut: int):
    """Return (characters before the first blank line, at most three lines, whether that hook fits before the cut).
    LinkedIn shows about three lines before "see more", so a post with single line breaks is not one long hook."""
    hook = "\n".join(re.split(r"\n\s*\n", text.strip("\n"), maxsplit=1)[0].split("\n")[:3])
    return len(hook), len(hook) <= cut


def read(path: str) -> str:
    """The file's text. An unreadable, non-UTF-8 or empty file raises ValueError: nothing was counted."""
    try:
        if path == "-":
            text = sys.stdin.read()
        else:
            with open(path, encoding="utf-8-sig") as fh:
                text = fh.read()
    except (OSError, UnicodeDecodeError) as e:
        raise ValueError(f"cannot read {path}: {getattr(e, 'strerror', None) or 'not plain UTF-8 text'}") from None
    if not text.strip():
        raise ValueError(f"{path} is empty, nothing was counted")
    return text


# Self-setup: project facts from .crew/ (a flag you type wins, then the saved key, then the built-in default).
CREW_SLUG = "social-content-creator-agent"
CREW_KEYS = {'see_more_cut': ('--cut', 'linkedin'), 'long_dash': ('--long-dash', None), 'serial_comma': ('--serial-comma', None)}


def _read_crew_keys(path):
    """Read `key: value` lines above the first `## ` heading of a .crew/ file. Missing file: no keys."""
    import re as _re
    keys = {}
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return keys
    for line in text.splitlines():
        if line.startswith("## "):
            break
        m = _re.match(r"^\s*(?:[-*]\s+)?([A-Za-z0-9_]+):\s*(.+?)\s*$", line)
        if m:
            keys[m.group(1).lower()] = m.group(2)
    return keys


def _with_crew_profile(argv):
    """Take out --profile PATH (default .crew/profile.md) and fill flags the user did not type from the saved keys."""
    import os as _os
    path, rest, i = _os.path.join(".crew", "profile.md"), [], 0
    while i < len(argv):
        a = argv[i]
        if a == "--profile" and i + 1 < len(argv):
            path, i = argv[i + 1], i + 2
            continue
        if a.startswith("--profile="):
            path, i = a.split("=", 1)[1], i + 1
            continue
        rest.append(a)
        i += 1
    keys = _read_crew_keys(path)
    keys.update(_read_crew_keys(_os.path.join(_os.path.dirname(path) or ".", CREW_SLUG + ".md")))
    for key, (flag, sub) in CREW_KEYS.items():
        subs = (sub,) if isinstance(sub, str) else tuple(sub or ())
        if key not in keys or (subs and not any(x in rest for x in subs)) or "-h" in rest or "--help" in rest:
            continue
        if any(len(x) > 2 and flag.startswith(x.split("=")[0]) for x in rest):
            continue
        rest += [flag, keys[key]]
    return rest


def main(argv=None, out=sys.stdout) -> int:
    argv = _with_crew_profile(sys.argv[1:] if argv is None else list(argv))
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("platform", choices=["x", "linkedin"])
    ap.add_argument("files", nargs="+")
    ap.add_argument("--cut", type=int, default=210, help="LinkedIn see-more cut in characters (default 210, varies by device)")
    ap.add_argument("--long-dash", default="flag", help="flag (default) or allow em dashes")
    ap.add_argument("--serial-comma", default="flag", help="flag (default) or off for a comma before the final and/or")
    args = ap.parse_args(argv)
    try:
        off = parse_off(args.long_dash, args.serial_comma)
    except ValueError as err:
        print(f"count_chars: {err}", file=sys.stderr)
        return 2
    over = 0
    for path in args.files:
        try:
            text = read(path)
        except ValueError as err:
            print(f"count_chars: {err}", file=sys.stderr)
            return 2
        if args.platform == "x":
            for n, post in enumerate(split_posts(text), 1):
                length = x_length(post)
                flag = "OVER" if length > X_LIMIT else "ok"
                over += length > X_LIMIT
                print(f"{path} post {n}: {length}/{X_LIMIT} {flag}", file=out)
                for hit in punctuation_hits(post, off):
                    print(f"{path} post {n}: STYLE {hit}", file=out)
        else:
            length, fits = linkedin_hook(text, args.cut)
            over += not fits
            print(f"{path} hook: {length} chars, cut {args.cut}: {'ok' if fits else 'HOOK RUNS PAST SEE MORE'}", file=out)
            print(f"{path} total: {len(text.strip())}/3000", file=out)
            over += len(text.strip()) > 3000
            for hit in punctuation_hits(text, off):
                print(f"{path}: STYLE {hit}", file=out)
    return 1 if over else 0


if __name__ == "__main__":
    sys.exit(main())

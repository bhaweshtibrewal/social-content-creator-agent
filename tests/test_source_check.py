import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "social-content-creator-agent"
SCRIPT = SKILL / "scripts" / "source_check.py"
sys.path.insert(0, str(SCRIPT.parent))
import source_check as C  # noqa: E402


def kinds(draft, notes):
    return [(k, t) for _, k, t in C.check(draft, notes)[0]]


def run(draft, notes):
    with tempfile.TemporaryDirectory() as tmp:
        d, n = pathlib.Path(tmp, "d.txt"), pathlib.Path(tmp, "n.txt")
        d.write_bytes(draft)
        n.write_bytes(notes)
        r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(d), "--notes", str(n)], capture_output=True, text=True, timeout=60)
    assert "Traceback" not in r.stderr, r.stderr
    return r


def test_empty_missing_and_binary_files_stop():
    for d, n in ((b"", b"a"), (b"a", b" \n"), (b"\xff\xfe\x00", b"a")):
        r = run(d, n)
        assert r.returncode == 2 and r.stderr.startswith("source_check:")
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), "none.txt", "--notes", "none.txt"], capture_output=True, text=True)
    assert r.returncode == 2 and "cannot read" in r.stderr


def test_one_line_with_nothing_to_look_up():
    r = run(b"We write short posts.\n", b"short posts\n")
    assert r.returncode == 0 and "0 number(s)" in r.stdout


def test_numbers_in_any_form():
    assert kinds("It cost $1,234.50 and took three days.", "1234.5 dollars, 3 days") == []
    assert kinds("Twenty-one shops", "21 shops") == []
    assert kinds("21 shops", "twenty-one shops") == []
    assert kinds("It is 3x faster on 5 May", "it was fast in May") == [("number", "3"), ("number", "5")]
    assert kinds("1,000 people", "1000 people") == []
    assert kinds("10 people", "1000 people") == [("number", "10")]


def test_list_numbers_thread_counts_and_links_are_not_facts():
    assert kinds("1. Write the line\n2/5 Then wait\nhttps://example.com/2027/99", "write the line then wait") == []


def test_quotes_with_commas_and_curly_marks():
    notes = 'She said: "I stopped, finally, being angry on Mondays."'
    assert kinds("“I stopped, finally, being angry on Mondays.”", notes) == []
    assert kinds('"It changed my whole life"', notes) == [("quote", "It changed my whole life")]


def test_names():
    assert ("name", "Dana Ferreira") in kinds("We asked Dana Ferreira about it.", "Dana said so")
    assert ("name", "Dana Ferreira") in kinds("Dana Ferreira told us.", "Dana said so")
    assert kinds("I asked Dana's sister. Then we left.", "dana has a sister") == []


def test_claims():
    assert ("claim", "studies show") in kinds("Studies show it works.", "it works")
    assert kinds("I always refund.", "always") == []


def test_shown_runs_are_real():
    ex = ROOT / "examples" / "interview"
    for d, code in (("draft-1.txt", 1), ("draft-2.txt", 0)):
        r = subprocess.run([sys.executable, "-I", str(SCRIPT), d, "--notes", "notes.txt"], capture_output=True, text=True, cwd=ex)
        assert r.returncode == code
        for f in (ROOT / "README.md", SKILL / "references" / "worked-example.md"):
            assert r.stdout.strip() in f.read_text(encoding="utf-8")


def test_hundred_and_thousand_words_are_one_number():
    assert kinds("two hundred shops", "200 shops") == []
    assert kinds("200 shops", "two hundred shops") == []
    assert kinds("Three thousand people", "3000 people") == []
    assert kinds("a hundred shops", "100 shops") == []
    assert kinds("two hundred shops", "300 shops") == [("number", "two hundred")]

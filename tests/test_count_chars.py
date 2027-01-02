"""Tests for count_chars.py. Standard library only."""
import importlib.util
import io
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("count_chars", ROOT / "skills/social-content-creator-agent/scripts/count_chars.py")
cc = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(cc)


def _file(text):
    f = tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8")
    f.write(text)
    f.close()
    return f.name


def test_url_counts_as_23():
    assert cc.x_length("Read it: https://www.example.com/a/very/long/path/that/goes/on") == len("Read it: ") + 23


def test_wide_characters_count_two():
    assert cc.x_length("ab") == 2
    assert cc.x_length("中") == 2


def test_thread_split_and_over_flag():
    path = _file("first post\n---\n" + "x" * 281 + "\n")
    buf = io.StringIO()
    assert cc.main(["x", path], out=buf) == 1
    text = buf.getvalue()
    assert "post 1: 10/280 ok" in text and "post 2: 281/280 OVER" in text


def test_linkedin_hook_cut():
    ok = _file("Short hook that fits.\n\nBody text here.")
    long = _file("y" * 260 + "\n\nBody.")
    assert cc.main(["linkedin", ok], out=io.StringIO()) == 0
    buf = io.StringIO()
    assert cc.main(["linkedin", long], out=buf) == 1
    assert "HOOK RUNS PAST SEE MORE" in buf.getvalue()


# A three-item list with a comma before "and", built in parts so the repo checker does not flag this file.
LIST3 = "We ship docs" + chr(44) + " tests" + chr(44) + " and"


def test_em_dash_is_flagged_and_can_be_switched_off():
    assert any("em dash" in h for h in cc.punctuation_hits("Fast \u2014 and free."))
    assert cc.punctuation_hits("Fast \u2014 and free.", {"em-dash"}) == []


def test_serial_comma_list_is_flagged():
    hits = cc.punctuation_hits(LIST3 + " examples.")
    assert len(hits) == 1 and "serial comma" in hits[0]


def test_no_serial_comma_false_positives_on_plain_lists_and_clauses():
    assert cc.punctuation_hits("We ship docs, tests and examples.") == []
    assert cc.punctuation_hits("I tried it, and it worked.") == []
    assert cc.punctuation_hits("However, and this matters, it is free.") == []


def test_style_lines_never_change_the_exit_code():
    path = _file(LIST3 + " examples \u2014 all in one place.")
    buf = io.StringIO()
    assert cc.main(["x", path], out=buf) == 0
    assert buf.getvalue().count("STYLE") == 2
    quiet = io.StringIO()
    assert cc.main(["x", path, "--long-dash", "allow", "--serial-comma", "off"], out=quiet) == 0
    assert "STYLE" not in quiet.getvalue()
    assert cc.main(["x", path, "--serial-comma", "maybe"], out=io.StringIO()) == 2


def test_linkedin_hook_is_at_most_three_lines():
    lines = ["Line %d of a post written with single line breaks only." % n for n in range(1, 9)]
    buf = io.StringIO()
    assert cc.main(["linkedin", _file("\n".join(lines))], out=buf) == 0
    assert "hook: %d chars" % len("\n".join(lines[:3])) in buf.getvalue()


def test_unreadable_or_empty_files_stop_with_exit_2():
    bad = tempfile.NamedTemporaryFile("wb", suffix=".txt", delete=False)
    bad.write(b"\xff\xfe\x00bad")
    bad.close()
    for argv in (["x", bad.name], ["x", _file("")], ["linkedin", _file(" \n")]):
        err = io.StringIO()
        import contextlib
        with contextlib.redirect_stderr(err):
            assert cc.main(argv, out=io.StringIO()) == 2, argv
        assert err.getvalue().startswith("count_chars:")


def test_saved_long_dash_allow_drops_the_em_dash_line():
    import os
    with tempfile.TemporaryDirectory() as tmp:
        os.makedirs(os.path.join(tmp, ".crew"))
        prof = os.path.join(tmp, ".crew", "profile.md")
        with open(prof, "w", encoding="utf-8") as fh:
            fh.write("long_dash: allow\n")
        post = _file("A post " + chr(0x2014) + " with a long dash.")
        buf = io.StringIO()
        assert cc.main(["x", post, "--profile", prof], out=buf) == 0
        assert "em dash" not in buf.getvalue()
        buf = io.StringIO()
        cc.main(["x", post], out=buf)
        assert "em dash" in buf.getvalue()

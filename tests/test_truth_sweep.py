import contextlib
import importlib.util
import io
import pathlib
import shutil
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1] / "skills/chief-technology-officer-agent"
spec = importlib.util.spec_from_file_location("truth_sweep", ROOT / "scripts/truth_sweep.py")
ts = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ts)
HEAD = "item,status,path,proof,proof_date\n"


def run(files, tracker, *more, name="t.csv"):
    with tempfile.TemporaryDirectory() as t:
        for f, body in files.items():
            p = pathlib.Path(t, "repo", f)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(body)
        pathlib.Path(t, "repo").mkdir(exist_ok=True)
        tr = pathlib.Path(t, name)
        tr.write_bytes(tracker if isinstance(tracker, bytes) else tracker.encode())
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = ts.main(["--repo", str(pathlib.Path(t, "repo")), "--tracker", str(tr), "--today", "2026-03-31", *more])
        return code, buf.getvalue()


def test_labels():
    code = {"a.py": "x = 1\n"}
    for row, want in (("a,done,a.py,https://x.example/1,2026-03-20", "PROVEN LIVE"), ("a,done,a.py,https://x.example/1,2026-01-01", "CODE ONLY"),
                      ("a,done,a.py,,", "CODE ONLY"), ("a,done,b.py,https://x.example/1,2026-03-20", "NO EVIDENCE"), ("a,done,,,", "NO EVIDENCE"),
                      ("a,Done,../t.csv,,", "NO EVIDENCE"), ("a,done,a.py,it works,2026-03-20", "CODE ONLY"), ("a,done,a.py,https://x.example,20/03/2026", "CODE ONLY"),
                      ("a,done,a.py,https://x.example,2027-01-01", "CODE ONLY"), ("a,done,a.py:9,https://x.example,2026-03-20", "PROVEN LIVE")):
        c, out = run(code, HEAD + row + "\n")
        assert out.startswith(want), (row, out)
        assert c == (0 if want == "PROVEN LIVE" and ":9" not in row else 1), (row, c, out)


def test_status_words_in_any_case_and_unknown_ones_are_named():
    out = run({"a.py": "1"}, HEAD + "a,SHIPPED,a.py,,\nb,mostly,a.py,,\nc,Todo,,,\n")[1]
    assert "CODE ONLY      a" in out and "UNKNOWN STATUS b" in out and "1 not claimed" in out


def test_a_stub_is_named():
    assert "line 2" in run({"a.py": "def f():\n    raise NotImplementedError\n"}, HEAD + "a,done,a.py,https://x.example,2026-03-20\n")[1]


def test_nothing_checked_is_never_ok():
    for t in ("", HEAD, "item,status\na,done\n", "just text\n"):
        code, out = run({"a.py": "1"}, t)
        assert code == 2 and "NOTHING CHECKED" in out, out
    assert ts.main(["--repo", "/no/such", "--tracker", "x"]) == 2
    code, out = run({}, HEAD + "a,todo,,,\n")
    assert code == 1 and "NOT CHECKED: no code file" in out


def test_comma_and_quote_in_a_field_and_utf16():
    t = HEAD + '"Pay, with ""card""",done,a.py,https://x.example,2026-03-20\n'
    assert 'Pay, with "card"' in run({"a.py": "1"}, t)[1]
    assert "PROVEN LIVE" in run({"a.py": "1"}, t.encode("utf-16"))[1]


def test_settings_two_values_missing_name_and_closed_env():
    code, out = run({"a.js": "process.env.PAY_ON; process.env['MAIL_KEY']", "b.py": "os.environ.get('DB_URL')", ".env": "SECRET_ONE=abc",
                     ".env.example": "PAY_ON=true\nDB_URL=postgres-secret-text\n", "wrangler.toml": '[vars]\nPAY_ON = "false"\n'}, HEAD + "a,todo,,,\n")
    assert "MAIL_KEY (a.js:1)" in out and "SAME SWITCH, TWO VALUES  PAY_ON: on in .env.example, off in wrangler.toml" in out
    assert "secret-text" not in out and "SECRET_ONE" not in out and "abc" not in out and "1 real .env" in out


def test_changes_that_are_not_committed():
    if not shutil.which("git"):
        print("NOT RUN: git is not here")
        return
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(["git", "init", "-q", t], check=True)
        p = pathlib.Path(t, "a.py")
        p.write_text("1")
        assert ts.not_committed(pathlib.Path(t), p)


def test_worked_example_shows_what_the_script_prints():
    with tempfile.TemporaryDirectory() as t:
        shutil.copytree(ROOT / "scripts/sample-app", pathlib.Path(t, "s"))
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            assert ts.main(["--repo", f"{t}/s", "--tracker", f"{t}/s/tracker.md", "--today", "2026-03-31"]) == 1
    assert buf.getvalue().strip() in (ROOT / "references/worked-example.md").read_text()

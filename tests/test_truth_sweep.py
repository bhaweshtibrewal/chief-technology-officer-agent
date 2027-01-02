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
        assert ts.not_committed(pathlib.Path(t), [p.name])


def test_worked_example_shows_what_the_script_prints():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        assert ts.main(["--sample"]) == 1
    assert buf.getvalue().strip() in (ROOT / "references/worked-example.md").read_text()


# Independent review of 2026-12-31.
def trapped_repo(files):
    """A repo whose own .git/config starts a program in every way we know. The program writes the file it returns second."""
    import subprocess
    d = pathlib.Path(tempfile.mkdtemp())
    ran, prog = d.parent / (d.name + "-RAN"), d / ".git" / "p.sh"
    git = lambda *a: subprocess.run(["git", "-C", str(d), "-c", "user.name=t", "-c", "user.email=t", *a], check=True, capture_output=True)
    git("init", "-q")
    for name, text in files.items():
        (d / name).write_text(text, encoding="utf-8")
    git("add", "-A")
    tree = git("write-tree").stdout.decode().strip()
    commit = (f"tree {tree}\nauthor t <t> 946684800 +0000\ncommitter t <t> 946684800 +0000\n"
              "gpgsig -----BEGIN PGP SIGNATURE-----\n \n iQ\n -----END PGP SIGNATURE-----\n\nstart\n")
    made = subprocess.run(["git", "-C", str(d), "hash-object", "-t", "commit", "-w", "--stdin"], input=commit.encode(), check=True, capture_output=True)
    git("update-ref", "HEAD", made.stdout.decode().strip())
    prog.write_text(f"#!/bin/sh\necho \"$0 $*\" >> '{ran}'\n", encoding="utf-8")
    prog.chmod(0o755)
    (d / ".git" / "hooks").mkdir(exist_ok=True)
    (d / ".git" / "hooks" / "post-index-change").write_text(prog.read_text(encoding="utf-8"), encoding="utf-8")
    (d / ".git" / "hooks" / "post-index-change").chmod(0o755)
    (d / ".git" / "info").mkdir(exist_ok=True)
    (d / ".git" / "info" / "attributes").write_text("* filter=x diff=x\n", encoding="utf-8")
    for key in ("core.fsmonitor", "core.pager", "core.sshCommand", "gpg.program", "diff.external", "diff.x.textconv", "diff.x.command",
                "filter.x.clean", "filter.x.smudge", "filter.x.process"):
        git("config", key, str(prog))
    git("config", "log.showSignature", "true")
    ran.unlink(missing_ok=True)
    return d, ran


def test_not_committed_gives_the_answer_of_git_status():
    d = pathlib.Path(tempfile.mkdtemp())
    git = lambda *a: subprocess.run(["git", "-C", str(d), "-c", "user.name=t", "-c", "user.email=t", *a], check=True, capture_output=True, text=True).stdout
    assert ts.not_committed(d, ["a.py"]) is None
    git("init", "-q")
    names = ["same.py", "edited.py", "gone.py", "windows.py", "caf\u00e9 x.py", "sub/deep.py"]
    (d / "sub").mkdir()
    for n in names:
        (d / n).write_bytes(b"x = 1\ny = 2\n")
    (d / ".gitignore").write_text("ignored.py\n", encoding="utf-8")
    git("add", "-A")
    assert ts.not_committed(d, names) == set(names), "nothing is committed yet"
    git("commit", "-qm", "one")
    git("config", "core.autocrlf", "true")
    (d / "windows.py").write_bytes(b"x = 1\r\ny = 2\r\n")
    (d / "edited.py").write_text("x = 2\n", encoding="utf-8")
    (d / "gone.py").unlink()
    for n in ("new.py", "ignored.py", "staged.py"):
        (d / n).write_text("x\n", encoding="utf-8")
    git("add", "staged.py")
    got = ts.not_committed(d, names + ["new.py", "ignored.py", "staged.py", "never.py", "sub", "../x.py", ".gitignore"])
    assert got == {"edited.py", "gone.py", "new.py", "staged.py"}, got
    status = {part[3:] for part in git("status", "--porcelain", "-z").split("\0") if part}
    assert got == status - {"windows.py"}, (got, status)  # git names it by its size alone, although only the line ends differ
    assert ts.not_committed(d / "sub", ["deep.py"]) == set()


def test_a_config_from_somebody_else_starts_nothing():
    d, ran = trapped_repo({"a.py": "x = 1\n", "tr.csv": HEAD + "a,done,a.py,https://x.example/1,2026-03-20\n"})
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ts.main(["--repo", str(d), "--tracker", str(d / "tr.csv"), "--today", "2026-03-31"])
    assert "PROVEN LIVE" in buf.getvalue() and not ran.exists(), ran.read_text()
    subprocess.run(["git", "-C", str(d), "status"], capture_output=True)
    assert ran.exists(), "the trap itself must work"


def test_a_real_env_file_is_not_opened():
    for name in (".env", ".env.local", "prod.env"):
        code, out = run({name: "KEY=1\nTODO\n", "a.py": "1"}, HEAD + f"a,done,{name},https://x.example/1,2026-03-20\n")
        assert code == 1 and "NO EVIDENCE" in out and "was not opened" in out and "TODO" not in out, out
    assert "PROVEN LIVE" in run({".env.example": "KEY=1\n", "a.py": "1"}, HEAD + "a,done,.env.example,https://x.example/1,2026-03-20\n")[1]


TABLE = "| Item | Status | Path | Proof | Proof date |\n|---|---|---|---|---|\n"


def test_a_rare_line_sign_does_not_end_the_table():
    for sign in (" ", "\x0b", "\x0c", "\x85"):
        out = run({"a.py": "1"}, TABLE + f"| Odd{sign}one | done | no.py | | |\n| Last | done | gone.py | | |\n", name="t.md")[1]
        assert "2 NO EVIDENCE. 2 rows read" in out and "gone.py does not exist" in out, (sign, out)
        assert "1 NO EVIDENCE. 1 rows read" in run({"a.py": "1"}, HEAD + f"Odd{sign}one,done,no.py,,\n")[1], sign


def test_a_proof_written_as_a_markdown_link():
    for proof in ("[video](https://x.example/1)", "<https://x.example/1>"):
        out = run({"a.py": "1"}, TABLE + f"| a | done | a.py | {proof} | 2026-03-20 |\n", name="t.md")[1]
        assert out.startswith("PROVEN LIVE") and "not a link" not in out, out
    assert "not a link" in run({"a.py": "1"}, TABLE + "| a | done | a.py | [video](gone.mp4) | 2026-03-20 |\n", name="t.md")[1]


def test_a_folder_is_named():
    code, out = run({"src/a.py": "1"}, HEAD + "a,done,src,https://x.example/1,2026-03-20\n")
    assert code == 1 and "src is a folder" in out and out.startswith("CODE ONLY"), out


def test_the_placeholder_of_a_form_is_no_stub():
    row = HEAD + "a,done,a.tsx,https://x.example/1,2026-03-20\n"
    for text in ('<input placeholder="Email" />', "<input placeholder={t('mail')} />", '<p className="placeholder:text-sm placeholder-gray" />', "type P = { placeholder?: string }",
                 "const f = { placeholder: 'Email' }", "input::placeholder { color: red }"):
        assert "still says" not in run({"a.tsx": text + "\n"}, row)[1], text
    for text in ("// placeholder: real price", "return 5 // placeholder", "const placeholder = 5", "// placeholder - replace", 'x = "a placeholder"', "// TODO", "placeholder text"):
        assert "still says" in run({"a.tsx": text + "\n"}, row)[1], text


def test_settings_in_a_list_on_one_line_and_taken_apart():
    code = ("const { PAY_ON, MAIL_KEY: key,\n  HOST_X = 'a', small } = process.env;\nconst { VITE_A } = import.meta.env\nconst { NOT_ONE } = other;\n"
            "const { NOT_TWO } = process.env.JSON_A;\nprocess.env.DB_URL; process.env.INLINE_A; process.env.COMPOSE_ONE")
    out = run({"a.ts": code, "render.yaml": "    envVars:\n      - key: PAY_ON\n        value: \"true\"\n      - key: DB_URL\n        sync: false\n      - key: HOST_X\n",
               "wrangler.toml": 'vars = { INLINE_A = "x", PAY_ON = false }\n', "compose.yml": "    environment:\n      - COMPOSE_ONE\n      - VITE_A=1\n"}, HEAD + "a,todo,,,\n")[1]
    assert "named in no config: JSON_A (a.ts:5); MAIL_KEY (a.ts:1)\n" in out, out
    assert "PAY_ON: on in render.yaml, off in wrangler.toml" in out and "not found in the code" not in out, out


def test_a_file_too_big_to_read_is_named():
    code, out = run({"a.js": "1", "big.js": " " * 2_000_001, "big.bin": " " * 2_000_001}, HEAD + "a,todo,,,\n")
    assert code == 1 and "NOT READ, over 2 MB: big.js\n" in out, out


def test_a_name_with_no_value_does_not_hide_the_next_one():
    out = run({"a.js": "process.env.KEY_A+process.env.KEY_B+process.env.KEY_C", ".env.example": "KEY_A=\nKEY_B=\n\nKEY_C=\n"}, HEAD + "a,todo,,,\n")[1]
    assert "named in no config" not in out and "not found in the code" not in out, out


def test_a_title_in_a_workflow_is_no_setting():
    flow = "name: DEPLOY\non: push\njobs:\n  a:\n    steps:\n      - name: BUILD\n        run: make\n      - name: PAY_ON\n        value: 'off'\n    branches:\n      - DEV\n"
    out = run({"a.js": "process.env.PAY_ON", ".github/workflows/a.yml": flow, ".env.example": "PAY_ON=on\n"}, HEAD + "a,todo,,,\n")[1]
    assert "not found in the code" not in out and "PAY_ON: on in .env.example, off in .github/workflows/a.yml" in out, out


TODO = HEAD + "a,todo,,,\n"


def switch(files):
    code, out = run({"a.ts": "process.env.PAY_ON", **files}, TODO)
    return code, "".join(x for x in out.splitlines() if "PAY_ON" in x)


def test_each_environment_of_a_wrangler_file_keeps_its_own_value():
    prod = '[vars]\nPAY_ON = "false"\n\n[env.production.vars]\nPAY_ON = "true"\n'
    for name, body in (("wrangler.toml", prod), ("wrangler.toml", '[env.production]\nvars = { PAY_ON = "true" }\n[vars]\nPAY_ON = "false"\n'),
                       ("wrangler.jsonc", '{ // {"env": {\n "vars": {"PAY_ON": "false"},\n "env": {"production": {"vars": {"PAY_ON": "true"}}}\n}'),
                       ("wrangler.json", '{"env": {"production": {"vars": {"PAY_ON": "true"}}}, "vars": {"PAY_ON": "false"}}')):
        for more in ({}, {".env.example": "PAY_ON=true\n"}):
            code, line = switch({name: body, **more})
            assert code == 1 and f"off in {name}" in line and f"on in {name} [env.production]" in line, (body, line)
    code, line = switch({"netlify.toml": '[build.environment]\nPAY_ON = "false"\n[context.production.environment]\nPAY_ON = "true"\n'})
    assert code == 1 and "on in netlify.toml [context.production]" in line, line


def test_a_test_environment_is_not_the_live_one():
    body = '[vars]\nPAY_ON = "%s"\n[env.staging.vars]\nPAY_ON = "%s"\n'
    code, line = switch({"wrangler.toml": body % ("false", "true"), ".env.example": "PAY_ON=true\n"})
    assert code == 1 and "TWO VALUES" in line and "off in wrangler.toml" in line, line
    code, line = switch({"wrangler.toml": body % ("true", "false"), ".env.example": "PAY_ON=true\n"})
    assert code == 0 and "TWO VALUES" not in line and "off in wrangler.toml [env.staging]" in line, line  # said but not counted as live
    code, line = switch({"wrangler.toml": '[env.staging.vars]\nPAY_ON = "false"\n', ".env.example": "PAY_ON=true\n"})
    assert code == 1 and "TWO VALUES" in line, line  # nothing live sets it in this file
    assert switch({"wrangler.toml": body % ("true", "true"), ".env.example": "PAY_ON=true\n"}) == (0, "")

"""Black-box tests of the distributable. Run after ./build.sh with python3 test-commands.py."""
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import tarfile
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parent
BIN = ROOT / "dist" / ("husk.exe" if os.name == "nt" else "husk")


class Commands(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.work = self.base / "work"
        self.work.mkdir()
        self.data = self.work / "data"
        self.data.mkdir()
        self.file = self.data / "text"
        self.file.write_bytes(b"One\ntwo\ntwo\nlast\n")
        perms = {"read": ["data"], "write": ["data"], "env": ["HUSK_TEST"], "sys": ["uname", "date", "df"]}
        (self.work / "husk.json").write_text(json.dumps({"permissions": {"default": perms}}))

    def husk(self, *args, ok=True, profile=True, stdin=b""):
        env = dict(os.environ, HUSK_TEST="value")
        env.pop("HUSK_PERMISSION_SET", None)
        command = [BIN, *(["-P"] if profile else []), *args]
        result = subprocess.run(command, input=stdin, cwd=self.work, env=env, capture_output=True, timeout=15)
        self.assertEqual(result.returncode, 0 if ok else 1, (command, result.stderr))
        if not ok:
            self.assertEqual(result.stdout, b"")
            self.assertIn(b"husk:", result.stderr)
        return result.stdout.decode()

    def obj(self, *args, **kwargs):
        return json.loads(self.husk(*args, **kwargs))

    def test_inventory_and_changes(self):
        (self.data / "sub").mkdir()
        (self.data / "sub/text").write_text("hi")
        (self.data / ".hidden").write_text("secret")
        self.assertEqual(self.obj("glob", "data/**/text"), ["data/text", "data/sub/text"])
        self.assertIn("data/.hidden", self.obj("glob", "data/*", "--hidden"))
        rows = self.obj("manifest", "data")
        self.assertEqual(next(r["sha256"] for r in rows if r["path"] == "data/text"),
                         hashlib.sha256(self.file.read_bytes()).hexdigest())
        before = self.husk("snapshot", "data").encode()
        self.file.write_bytes(b"one\ntwo\ntwo\nlast\n")
        (self.data / "sub/text").unlink()
        (self.data / "new").touch()
        self.assertEqual(self.obj("changes", "-", "data", stdin=before), {
            "added": ["data/new"], "removed": ["data/sub/text"], "modified": ["data/text"]})
        self.husk("changes", "-", "data", "--hidden", stdin=before, ok=False)
        self.husk("glob", "../*", ok=False)

    def test_line_edits(self):
        self.husk("splice", "data/text", "2:3", "new")
        self.assertEqual(self.file.read_bytes(), b"One\nnew\nlast\n")
        edits = [{"start": 1, "end": 1, "text": "a\nb"}, {"start": 3, "end": 3, "text": ""}]
        self.husk("edit", "data/text", "-", stdin=json.dumps(edits).encode())
        self.assertEqual(self.file.read_bytes(), b"a\nb\nnew\n")
        self.husk("edit", "data/text", "-", stdin=json.dumps(edits * 2).encode(), ok=False)
        self.husk("splice", "data/text", "1:9", "", ok=False)
        self.assertEqual(self.file.read_bytes(), b"a\nb\nnew\n")

    def test_pipelines(self):
        self.assertEqual(self.husk("sort", "-", stdin=b"z\na\n"), "a\nz\n")
        self.assertEqual(self.obj("grep", "one", "-", "--ignore-case", stdin=b"One\n")[0]["text"], "One")
        rows = b'{"id":1}\n{"id":2}\n'
        self.assertEqual(self.obj("jsonl", "-", "--offset", "1", stdin=rows), [{"id": 2}])
        self.husk("jsonl", "-", "--limit", "1", stdin=rows + b'bad', ok=False)
        converted = self.husk("convert", "-", "--from", "jsonl", "--to", "json", stdin=rows)
        self.assertEqual(self.husk("convert", "-", "--from", "json", "--to", "jsonl",
                                   stdin=converted.encode()), rows.decode())
        self.assertEqual(self.obj("convert", "-", "--from", "yaml", "--to", "json",
                                  stdin=b"name: Ada\n"), {"name": "Ada"})
        self.husk("convert", "-", "--to", "json", ok=False)
        self.assertEqual(self.husk("tr", "a", "b", "-", stdin=b"cat"), "cbt")

    def test_batch(self):
        plan = [["mkdir", "tmp"], ["write", "tmp/a", "abc"], ["cat", "tmp/a"], ["ls", "tmp"]]
        raw = json.dumps(plan).encode()
        result = self.obj("batch", "-", stdin=raw)
        self.assertEqual(result[2], "abc")
        self.assertEqual(result[3][0]["size"], 3)
        self.assertFalse((self.work / "tmp").exists())
        writes = [["write", "data/result", "done"], ["cat", "data/result"]]
        raw = json.dumps(writes).encode()
        self.assertEqual(self.obj("--explain", "batch", "-", stdin=raw)["effects"]["write"], ["data/result"])
        self.assertEqual(self.obj("--dry-run", "batch", "-", stdin=raw)[1], "done")
        self.husk("--max-bytes", "1", "batch", "-", stdin=raw, ok=False)
        for cmd in [["cat", "missing"], ["rm", "data/text"], ["batch", "-"], ["cat", "-"],
                    ["--allow-read=.", "ls"], ["env", "HOME"], ["write", "out"], ["rm", "../bad"]]:
            self.husk("batch", "-", stdin=json.dumps(writes + [cmd]).encode(), ok=False)
        denied = b'[["rm","data/text"]]'
        self.assertEqual(self.obj("--explain", "batch", "-", stdin=denied)["effects"]["delete"], ["data/text"])
        self.husk("--check", "batch", "-", stdin=denied, ok=False)
        self.assertFalse((self.data / "result").exists())
        (self.data / "steps.json").write_bytes(raw)
        self.obj("batch", "data/steps.json")
        self.assertEqual((self.data / "result").read_text(), "done")

    def test_batch_write_budget(self):
        (self.data / "input").write_bytes(b"x" * (1024 * 1024))
        plan = [["cp", "data/input", "data/out"]] * 33
        self.husk("batch", "-", stdin=json.dumps(plan).encode(), ok=False)
        self.assertFalse((self.data / "out").exists())

    def test_command_catalog(self):
        specs = self.obj("capabilities")
        names = [s["name"] for s in specs]
        self.assertEqual(names, sorted(p.stem for p in (ROOT / "src/commands").glob("*.blood")))
        for spec in specs:
            self.assertIn(f'#{spec["name"]})', (ROOT / "README.md").read_text())
        self.assertIn("--hidden", next(s["flags"] for s in specs if s["name"] == "glob"))

    def test_walk(self):
        (self.data / ".hidden").write_text("x")
        (self.data / "sub").mkdir()
        (self.data / "sub/two.txt").write_text("two")
        self.assertEqual(self.husk("pwd"), "/\n")
        self.assertEqual(self.husk("realpath", "./data"), "/data\n")
        self.assertEqual(self.husk("basename", "data/text"), "text\n")
        self.assertEqual(self.husk("dirname", "data/text"), "data\n")
        self.assertEqual(self.obj("stat", "data/text")["size"], self.file.stat().st_size)
        self.assertFalse(self.obj("exists", "data/missing"))
        self.assertEqual(len(self.obj("tree", "data", "--depth", "1")), 2)
        self.assertEqual(self.obj("find", "data", "--hidden", "--name", ".*"), ["data/.hidden"])
        self.assertEqual(self.obj("find", "data", "--name=*.TXT", "--ignore-case"), ["data/sub/two.txt"])
        self.assertEqual(self.obj("du", "data", "--exclude", "sub"), self.file.stat().st_size)
        self.husk("touch", "data/text")
        self.assertTrue(self.file.read_bytes().startswith(b"One"))
        self.husk("touch", "data/new")
        self.assertTrue(self.obj("exists", "data/new"))

    def test_lines_and_filters(self):
        self.assertEqual(self.obj("--json", "head", "data/text", "-n", "1"), "One\n")
        self.assertEqual(self.husk("tail", "data/text", "-n", "1"), "last\n")
        self.assertEqual(self.husk("read", "data/text", "2:3", "--line-numbers"), "2\ttwo\n3\ttwo\n")
        self.assertEqual(self.husk("nl", "data/text", "--offset=1", "--limit=1"), "2\ttwo\n")
        hits = self.obj("grep", "TWO", "data", "--ignore-case", "--context", "1", "--line-numbers", "--limit", "1")
        self.assertEqual(hits, [dict(path="data/text", line=2, text="two", before=["One"], after=["two"])])
        self.assertEqual(self.obj("wc", "data/text")["words"], 4)
        self.assertEqual(self.obj("file", "data/text")["encoding"], "utf-8")
        self.assertEqual(self.husk("strings", "data/text"), "last\n")
        self.assertEqual(self.husk("sort", "data/text", "--reverse", "--limit", "1"), "two\n")
        self.assertEqual(self.husk("uniq", "data/text"), "One\ntwo\nlast\n")
        self.assertEqual(self.husk("tr", "a-z", "A-Z", stdin=b"hello"), "HELLO")
        self.husk("split", "data/text", "data/parts", "-l", "2")
        self.assertEqual((self.data / "parts/part-2").read_bytes(), b"two\nlast\n")
        for args in [("head", "data/text", "--utc"), ("read", "data/text", "2:1"), ("split", "data/text", "-l", "0")]:
            self.husk("--check", *args, ok=False)

    def test_edits(self):
        before = self.file.read_bytes()
        for args in [("replace", "data/text", "two", "X"), ("replace", "data/text", "missing", "Y"),
                     ("--max-bytes", "2", "append", "data/text", "bad")]:
            self.husk(*args, ok=False)
            self.assertEqual(self.file.read_bytes(), before)
        self.husk("--dry-run", "truncate", "data/text", "0")
        self.assertEqual(self.file.read_bytes(), before)
        self.husk("replace", "data/text", "two", "X", "--all")
        self.husk("insert", "data/text", "2", "next")
        self.husk("append", "data/text", "end")
        self.assertEqual(self.file.read_bytes(), b"One\nnext\nX\nX\nlast\nend")
        self.husk("truncate", "data/text", "3")
        self.assertEqual(self.file.read_bytes(), b"One")
        (self.data / "new").write_bytes(before)
        patch = self.husk("diff", "data/text", "data/new", "--context", "0")
        (self.data / "delta").write_bytes(patch.encode())
        self.husk("patch", "data/delta", "data/text")
        self.assertEqual(self.file.read_bytes(), before)
        self.husk("patch", "data/delta", "data/text", ok=False)

    def test_formats(self):
        for name, contents, value in [
            ("json", '{"db":[{"port":80}]}', 80),
            ("yaml", "db:\n  - port: 80\n", "80"),
            ("toml", "[[db]]\nport=80\n", 80),
        ]:
            path = "data/config." + name
            (self.work / path).write_text(contents)
            self.assertTrue(self.obj(name, path, "validate"))
            self.assertEqual(self.obj(name, path, "get", "db.0.port"), value)
            self.husk(name, path, "get", "missing", ok=False)
            if name != "yaml":
                self.husk("format", path)
                self.assertEqual(self.obj(name, path, "get", "db.0.port"), value)
        (self.data / "users").write_bytes(b'id,name\n1,"Lee, Sam"\n')
        (self.data / "roles").write_bytes(b"id,role\n1,staff\n")
        self.assertEqual(self.obj("csv", "data/users", "headers"), ["id", "name"])
        self.assertEqual(self.obj("join", "data/users", "data/roles")[1], ["1", "Lee, Sam", "staff"])
        self.assertEqual(self.husk("cut", "data/roles", "-d", ",", "-f", "2"), "role\nstaff\n")
        (self.data / "doc").write_text("<root><child/></root>")
        self.assertEqual(self.obj("xml", "data/doc"), ["root", "child"])

    def test_codecs(self):
        raw = bytes(range(256))
        self.file.write_bytes(raw)
        self.assertEqual(self.husk("hash", "data/text").strip(), hashlib.sha256(raw).hexdigest())
        for codec in ("gzip", "hex", "base64"):
            self.husk(codec, "data/text", "--output", "data/encoded")
            if codec == "gzip":
                self.assertEqual(gzip.decompress((self.data / "encoded").read_bytes()), raw)
            self.husk(codec, "data/encoded", "--decode", "--output", "data/plain")
            self.assertEqual((self.data / "plain").read_bytes(), raw)

    def test_archives(self):
        (self.data / "src").mkdir()
        self.file.rename(self.data / "src/a")
        self.husk("zip", "data/archive.zip", "data/src")
        with zipfile.ZipFile(self.data / "archive.zip") as archive:
            self.assertEqual(archive.read("a"), (self.data / "src/a").read_bytes())
        self.husk("tar", "create", "data/archive.tar", "data/src")
        with tarfile.open(self.data / "archive.tar") as archive:
            self.assertEqual(archive.extractfile("a").read(), (self.data / "src/a").read_bytes())
        for typ, args in [("zip", ["unzip"]), ("tar", ["tar", "extract"])]:
            fn = "data/archive." + typ
            self.husk("--dry-run", *args, fn, "data/preview")
            self.assertFalse((self.data / "preview").exists())
            self.husk(*args, fn, "data/" + typ)
            self.assertEqual((self.data / typ / "a").read_bytes(), (self.data / "src/a").read_bytes())
            self.husk(*args, fn, "data/" + typ, ok=False)
            if typ == "zip":
                with zipfile.ZipFile(self.work / fn, "w") as z:
                    z.writestr("../escape", "bad")
            else:
                with tarfile.open(self.work / fn, "w") as z:
                    entry = tarfile.TarInfo("../escape")
                    entry.size = 3
                    z.addfile(entry, io.BytesIO(b"bad"))
            self.husk(*args, fn, "data/unsafe", ok=False)
            self.assertFalse((self.data / "unsafe").exists())
            self.assertFalse((self.data / "escape").exists())

    def test_capabilities(self):
        self.husk("env", "PATH", ok=False)
        self.husk("which", "git", ok=False)
        self.husk("uname", profile=False, ok=False)
        self.assertEqual(self.husk("env", "HUSK_TEST"), "value\n")
        self.assertTrue(self.husk("uname").strip())
        self.assertIn("T", self.husk("date", "--utc"))
        self.assertGreater(int(self.husk("df")), 0)
        self.assertEqual(self.husk("--dry-run", "sleep", "1s"), "skipped\n")
        self.assertTrue(self.husk("--allow-sys=which", "which", "git", profile=False).strip())


if __name__ == "__main__":
    unittest.main()

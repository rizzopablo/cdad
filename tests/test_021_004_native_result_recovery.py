#!/usr/bin/env python3
"""021-004 RED - `record --recover-native`: the child's final text is obtained
from the configured session store (audit A1-A8).

Contract: `docs/specs/021-004-native-result-record/spec.md` (PC-1..PC-6; PC-7 is
assigned to contextual review). Audit: `test-audit.md` of the same folder.
Store shape: `store-observation.md` of the same folder.

Black box: the entry `cdad_dispatch.py` and the real `opencode` module run as
processes against a disposable project, a redirected user config and a
disposable SQLite store. No product code is imported.

Fixture assumptions (the observation does not list every column): the
`session_message` columns are those already used by the suite's stores;
`session_part` has `id, session_id, message_id, ordinal, data`. The section
declares standalone mode, as the existing native selection fixtures do.

Refusals: an unknown `--recover-native` would also give "nonzero, no effects",
so every refusal case requires the diagnosis of its own cause. Cases of one
test are all run and reported together.

021-008 (PC-5, PC-6, PC-7; audit N1-N4) adds four tests at the end. Contract:
`docs/specs/021-008-technical-debt/spec.md`. The concurrency test observes the
product from outside: a `sitecustomize` module traces the SQLite statements of
the product processes and runs one writer commit at a fixed point.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import re
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_004_002_t2_bootstrap import FEATURE_ID, build_project, read_state
from test_005_009_t1_interface import OUTPUT_KEYS, dispatch_records

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = REPO_ROOT / "skills" / "cdad-cycle" / "scripts"
ENTRY = SCRIPTS / "cdad_dispatch.py"
PACKET_CLI = SCRIPTS / "cdad_packet.py"
RESULT_CLI = SCRIPTS / "cdad_result.py"
CONTINUITY_CLI = SCRIPTS / "cdad_continuity.py"

RUNTIME = "opencode"
VERSION = "2.6.7"
AGENT = "cdad-test-writer"
ATTEMPT = "nat021-a1"
OTHER_ATTEMPT = "nat021-b2"
CHILD = "ses_nat021child"
PARENT = "ses_nat021parent"

MOMENT = dt.datetime(2026, 12, 23, 2, 0, 0, tzinfo=dt.timezone.utc)
SINCE = MOMENT.strftime("%Y-%m-%dT%H:%M:%SZ")
T0 = int(MOMENT.timestamp() * 1000)

PREAMBLE = "You are a subagent spawned by another session.\n" * 2

# Awkward on purpose: trailing spaces, CRLF, decomposed (non-NFC) accent, a
# fragment boundary inside a line and no final newline.
FRAGMENTS = (
    "# Final report   \r\n",
    "cafe\u0301 split across ",
    "two fragments, no final newline",
)
FINAL_BYTES = "".join(FRAGMENTS).encode("utf-8")
EARLIER_TEXT = "Earlier progress note, never the final answer."

FAKE_BINARY = """#!/usr/bin/env python3
import sys
if "--version" in sys.argv[1:]:
    print("%s")
    sys.exit(0)
sys.exit(2)
""" % VERSION


def diagnosis_of(proc: subprocess.CompletedProcess, noise: tuple = ()) -> str:
    """The declared diagnosis: stderr without the usage block, plus the
    envelope's `diagnosis` field (never the envelope's key names)."""
    error = re.sub(r"(?s)^usage:.*?(?=^\S+: error:)", "", proc.stderr or "",
                   flags=re.M)
    out = proc.stdout or ""
    try:
        out = str(json.loads(out).get("diagnosis") or "")
    except (ValueError, AttributeError):
        pass
    text = error + "\n" + out
    for value in noise:
        text = text.replace(value, "<x>")
    return text.strip()


def envelope_of(proc: subprocess.CompletedProcess) -> dict:
    try:
        out = json.loads(proc.stdout)
    except ValueError:
        return {}
    return out if isinstance(out, dict) else {}


LATER_TEXT = "REWRITTEN after the child stopped being eligible"

# Loaded by the product processes only when the test puts it on PYTHONPATH.
# Exceptions inside a trace callback are swallowed, hence the outcome file.
INTERLEAVE_HOOK = r'''
import os
import re
import sqlite3

_STORE = os.environ.get("CDAD_TEST_HOOK_STORE")

if _STORE:
    _TABLE = os.environ["CDAD_TEST_HOOK_TABLE"]
    _OUT = os.environ["CDAD_TEST_HOOK_OUT"]
    _PART = os.environ["CDAD_TEST_HOOK_PART"]
    _connect = sqlite3.connect
    _seen = {"session": False, "fired": False}

    def _reads(table, sql):
        return re.search(r'(?is)\b(from|join)\s+(main\.)?["`\[]?%s\b' % table,
                         sql)

    def _write():
        db = _connect(_STORE, timeout=0, isolation_level=None)
        try:
            db.execute("BEGIN IMMEDIATE")
            db.execute("UPDATE session_v2 SET idle_outcome = 'failed'")
            db.execute("UPDATE session_part SET data = ? "
                       "WHERE message_id = 'msg_081' AND ordinal = 3",
                       (_PART,))
            db.execute("COMMIT")
            return "committed"
        except sqlite3.OperationalError as exc:
            if db.in_transaction:
                db.execute("ROLLBACK")
            return "locked" if "locked" in str(exc) else "error: %s" % exc
        finally:
            db.close()

    def _trace(sql):
        if _reads("session_v2", sql):
            _seen["session"] = True
        if (_seen["fired"] or not _seen["session"] or os.path.exists(_OUT)
                or not _reads(_TABLE, sql)):
            return
        _seen["fired"] = True
        try:
            outcome = _write()
        except BaseException as exc:
            outcome = "error: %r" % exc
        with open(_OUT, "w", encoding="utf-8") as handle:
            handle.write(outcome)

    def connect(database, *args, **kwargs):
        db = _connect(database, *args, **kwargs)
        if _STORE in str(database):
            db.set_trace_callback(_trace)
        return db

    sqlite3.connect = connect
'''


class Cases:
    """Run every partition and report all failures (no `subTest`)."""

    def __init__(self) -> None:
        self.failures: list = []
        self.total = 0

    def run(self, name: str, body) -> None:
        self.total += 1
        try:
            body()
        except AssertionError as exc:
            self.failures.append("[%s] %s" % (name, str(exc)[:500]))

    def check(self) -> None:
        if self.failures:
            raise AssertionError("%d of %d cases failed:\n%s" % (
                len(self.failures), self.total, "\n".join(self.failures)))


class TestNativeResultRecovery(unittest.TestCase):
    maxDiff = None

    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory(prefix="cdad-021004-")
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.config_home = self.base / "config-home"
        self.config_home.mkdir()
        self.binary = self.base / "opencode-fake"
        self.binary.write_text(FAKE_BINARY, encoding="utf-8")
        self.binary.chmod(0o755)
        self.store = self.base / "sessions.db"
        self.projects = 0
        self.write_config()
        self.new_project()

    # -- harness -------------------------------------------------------------

    def run_cli(self, script: Path, *args, extra_env: dict | None = None
                ) -> subprocess.CompletedProcess:
        env = os.environ.copy()
        env["XDG_CONFIG_HOME"] = str(self.config_home)
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        for name in ("OPENCODE_PASSWORD", "OPENCODE_SERVER_PASSWORD",
                     "CDAD_EXEC_CONFIG"):
            env.pop(name, None)
        env.update(extra_env or {})
        return subprocess.run(
            [sys.executable, str(script), *map(str, args)],
            cwd=str(self.root), env=env, capture_output=True, text=True,
            timeout=120)

    def ok(self, proc: subprocess.CompletedProcess, what: str) -> str:
        self.assertEqual(proc.returncode, 0, "fixture: %s failed:\n%s%s"
                         % (what, proc.stdout[-800:], proc.stderr[-800:]))
        return proc.stdout

    def new_project(self) -> None:
        self.projects += 1
        self.root = self.base / ("project-%d" % self.projects)
        build_project(self.root)
        self.ok(self.run_cli(
            PACKET_CLI, "prepare", "--project-root", self.root, "--role",
            "test-writer", "--substage", "red", "--objective",
            "021-004 recovery fixture"), "prepare")
        state = read_state(self.root)
        self.execution_id = state["execution"]["id"]
        self.packet_id = state["active_packet"]["id"]

    def packet_dir(self, packet_id: str | None = None) -> Path:
        return (self.root / ".cdad-execution" / "packets"
                / (packet_id or self.packet_id))

    def render(self, route: str) -> str:
        args = ["render", "--project-root", self.root, "--request",
                self.packet_dir() / "REQUEST.json"]
        if route == "C":
            args += ["--route", "C"]
        env = os.environ.copy()
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        proc = subprocess.run(
            [sys.executable, str(PACKET_CLI), *map(str, args)],
            cwd=str(self.root), env=env, capture_output=True, timeout=120)
        self.assertEqual(proc.returncode, 0, "fixture: render %s" % route)
        return proc.stdout.decode("utf-8")

    def dispatch_text(self, route: str = "C", attempt: str = ATTEMPT,
                      lines: list | None = None, body: str | None = None
                      ) -> str:
        """The stored user text: runtime preamble, attempt line, packet
        identification (route C: plus locator lines; route A: nothing after)."""
        if lines is None:
            lines = ["CDAD native attempt: %s" % attempt]
        if body is None:
            body = self.render(route)
            if route == "C":
                body = body.rstrip("\n") + (
                    "\n\nLocator lines (grant no authority):\n"
                    "product root: %s\n" % self.root)
        return PREAMBLE + "".join(line + "\n" for line in lines) + body

    def write_config(self, runtime_id: str = RUNTIME) -> Path:
        path = self.config_home / "cdad" / "runtimes.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"version": 1, "runtimes": {runtime_id: {
            "binary": str(self.binary), "binary_version": VERSION,
            "mode": "standalone", "auto": True,
            "sessions_db": str(self.store),
            "wait": {"timeout_seconds": 5}}}}) + "\n", encoding="utf-8")
        return path

    # -- store ----------------------------------------------------------------

    def native_turn(self, text: str | None = None) -> dict:
        """A successfully finished child as observed: earlier tool-call turns,
        a final assistant message with empty inline content, its text in
        `session_part`, and a terminal idle row."""
        def assistant(seq: int, finish: str) -> dict:
            return {"id": "msg_%03d" % seq, "seq": seq, "type": "assistant",
                    "data": {"agent": AGENT, "content": [], "finish": finish,
                             "time": {"created": T0 + seq * 1000,
                                      "completed": T0 + seq * 1000 + 500}}}

        def part(message: str, ordinal: int, data) -> dict:
            return {"id": "prt_%s_%d_%d" % (message, ordinal, len(parts)),
                    "message_id": message, "ordinal": ordinal, "data": data}

        messages = [
            {"id": "msg_004", "seq": 4, "type": "user",
             "data": {"text": text if text is not None
                      else self.dispatch_text(),
                      "time": {"created": T0 + 4000}}},
            assistant(7, "tool-calls"),
            assistant(15, "tool-calls"),
            assistant(81, "stop"),
            {"id": "msg_089", "seq": 89, "type": "idle",
             "data": {"outcome": "succeeded",
                      "time": {"created": T0 + 89000}}},
        ]
        parts: list = []
        parts.append(part("msg_007", 0, {"type": "text",
                                         "text": EARLIER_TEXT}))
        parts.append(part("msg_015", 0, {"type": "tool", "name": "read"}))
        # Final message: rows deliberately inserted out of ordinal order.
        parts.append(part("msg_081", 3, {"type": "text",
                                         "text": FRAGMENTS[2]}))
        parts.append(part("msg_081", 0, {"type": "reasoning",
                                         "text": "private reasoning"}))
        parts.append(part("msg_081", 1, {"type": "text",
                                         "text": FRAGMENTS[0]}))
        parts.append(part("msg_081", 2, {"type": "text",
                                         "text": FRAGMENTS[1]}))
        return {
            "session": {
                "id": CHILD, "parent_id": PARENT, "agent": AGENT,
                "model": json.dumps({"id": "fixture", "providerID": "fix"}),
                "time_created": T0 + 1000, "time_idle": T0 + 90000,
                "idle_outcome": "succeeded", "directory": str(self.root)},
            "messages": messages,
            "parts": parts,
        }

    def write_store(self, turn: dict, *, part_table: bool = True,
                    message_data: bool = True,
                    journal_mode: str | None = None) -> None:
        for suffix in ("", "-wal", "-shm", "-journal"):
            Path(str(self.store) + suffix).unlink(missing_ok=True)
        db = sqlite3.connect(str(self.store))
        try:
            if journal_mode is not None:
                mode = db.execute(
                    "PRAGMA journal_mode=%s" % journal_mode).fetchone()[0]
                self.assertEqual(mode, journal_mode, "fixture: journal mode")
            db.execute(
                "CREATE TABLE session_v2 (id TEXT PRIMARY KEY, parent_id TEXT,"
                " agent TEXT, model TEXT, time_created INTEGER NOT NULL,"
                " time_idle INTEGER, idle_outcome TEXT,"
                " directory TEXT NOT NULL)")
            row = turn["session"]
            db.execute("INSERT INTO session_v2 (%s) VALUES (%s)" % (
                ", ".join(row), ", ".join("?" * len(row))), list(row.values()))
            db.execute(
                "CREATE TABLE session_message (id TEXT PRIMARY KEY,"
                " session_id TEXT, type TEXT, seq INTEGER,"
                " time_created INTEGER, time_updated INTEGER%s)"
                % (", data TEXT" if message_data else ""))
            for item in turn["messages"]:
                values = [item["id"], CHILD, item["type"], item["seq"],
                          T0 + item["seq"] * 1000, T0 + item["seq"] * 1000]
                if message_data:
                    values.append(json.dumps(item["data"]))
                db.execute("INSERT INTO session_message VALUES (%s)"
                           % ", ".join("?" * len(values)), values)
            if part_table:
                db.execute(
                    "CREATE TABLE session_part (id TEXT, session_id TEXT,"
                    " message_id TEXT, ordinal INTEGER, data TEXT)")
                for item in turn["parts"]:
                    data = item["data"]
                    db.execute(
                        "INSERT INTO session_part VALUES (?, ?, ?, ?, ?)",
                        (item["id"], CHILD, item["message_id"],
                         item["ordinal"], data if isinstance(data, str)
                         else json.dumps(data)))
            db.commit()
        finally:
            db.close()

    # -- record and observations ----------------------------------------------

    def record(self, *extra, attempt: str = ATTEMPT, recover: bool = True,
               runtime: str = RUNTIME, session: str | None = CHILD,
               parent: str | None = PARENT, since: str | None = SINCE,
               json_output: bool = True, extra_env: dict | None = None
               ) -> subprocess.CompletedProcess:
        args = ["record", "--project-root", self.root, "--packet",
                self.packet_id, "--attempt-id", attempt, "--runtime", runtime]
        if json_output:
            args.append("--json")
        if recover:
            args.append("--recover-native")
        for flag, value in (("--session", session), ("--parent", parent),
                            ("--since", since)):
            if value is not None:
                args += [flag, value]
        return self.run_cli(ENTRY, *args, *extra, extra_env=extra_env)

    def records(self) -> dict:
        return dispatch_records(self.root, self.execution_id)

    def inbox(self) -> dict:
        base = self.root / ".cdad-execution" / "inbox"
        return {path.relative_to(base).as_posix(): path.read_bytes()
                for path in sorted(base.rglob("*")) if path.is_file()}

    def effects(self) -> tuple:
        """Durable effects: attempt ledger bytes, inbox bytes and receipts."""
        results = self.root / ".cdad-execution" / "runtime" / "results"
        return (
            {stem: Path(path).read_bytes()
             for stem, path in self.records().items()},
            self.inbox(),
            sorted(str(p) for p in results.rglob("*") if p.is_file()))

    def parts_staged(self) -> dict:
        return {name: data for name, data in self.inbox().items()
                if name != "RESULT.json"}

    def assert_surface(self, proc: subprocess.CompletedProcess) -> None:
        text = (proc.stdout or "") + (proc.stderr or "")
        self.assertNotIn(
            "unrecognized arguments", text,
            "`record --recover-native` does not exist: %s" % text[-300:])
        self.assertNotIn("Traceback", text, "crash, not a diagnosis: %s"
                         % text[-400:])

    def noise(self) -> tuple:
        return (str(self.base), self.packet_id, ATTEMPT, OTHER_ATTEMPT, CHILD,
                PARENT)

    def assert_refused(self, proc: subprocess.CompletedProcess, before: tuple,
                       *causes: str) -> None:
        """Nonzero exit, every cause regex in the diagnosis, no effects."""
        self.assert_surface(proc)
        text = diagnosis_of(proc, self.noise())
        self.assertNotEqual(proc.returncode, 0,
                            "must exit nonzero: %s" % proc.stdout[-400:])
        for cause in causes:
            self.assertRegex(text, "(?is)" + cause)
        self.assert_unchanged(before)

    def assert_blocked(self, proc: subprocess.CompletedProcess,
                       cause: str) -> None:
        out = envelope_of(proc)
        self.assertEqual(proc.returncode, 0, "blocked is exit 0: %s"
                         % diagnosis_of(proc, self.noise())[-400:])
        self.assertEqual(
            (out.get("termination"), out.get("delivery"),
             out.get("delivery_ref")), ("blocked", "none", None), out)
        self.assertRegex(diagnosis_of(proc, self.noise()), "(?is)" + cause)

    def assert_unchanged(self, before: tuple) -> None:
        after = self.effects()
        self.assertEqual(sorted(after[0]), sorted(before[0]),
                         "an attempt was registered")
        self.assertTrue(after == before,
                        "durable effects changed: inbox %s, receipts %s"
                        % (sorted(after[1]), after[2]))

    def refusal_case(self, cases: Cases, name: str, mutate, *causes: str,
                     **store) -> None:
        """One store partition: a valid turn, one mutation, a refusal."""
        def body() -> None:
            turn = self.native_turn()
            mutate(turn)
            self.write_store(turn, **store)
            before = self.effects()
            try:
                self.assert_refused(self.record(), before, *causes)
            finally:
                if self.effects() != before:
                    self.new_project()   # do not cascade into later cases
        cases.run(name, body)

    def recovered(self, proc: subprocess.CompletedProcess) -> dict:
        self.assert_surface(proc)
        self.assertEqual(proc.returncode, 0, "recovery failed: %s"
                         % diagnosis_of(proc, self.noise())[-500:])
        out = envelope_of(proc)
        self.assertEqual(set(out), set(OUTPUT_KEYS), proc.stdout[-500:])
        self.assertEqual(
            (out["termination"], out["delivery"], out["session"],
             out["attempt"]), ("completed", "staged", CHILD, ATTEMPT), out)
        return out

    # -- A1 -------------------------------------------------------------------

    def test_recover_native_stages_exact_final_text_and_receives(self) -> None:
        """A1 (PC-1, PC-2, PC-3, PC-4, PC-6), routes A and C: the last
        message's text parts, concatenated by ordinal, are staged byte for
        byte, one attempt is registered, only `receive` creates a receipt and
        it recovers the same bytes; the store is not written. Without the
        switch the same store stages nothing."""
        cases = Cases()

        def route_case(route: str) -> None:
            self.new_project()
            self.write_store(self.native_turn(self.dispatch_text(route)))
            store_before = self.store.read_bytes()

            self.recovered(self.record())

            self.assertEqual(sorted(self.records()), [ATTEMPT])
            record = json.loads(
                Path(self.records()[ATTEMPT]).read_text(encoding="utf-8"))
            self.assertEqual(record.get("session"), CHILD)
            descriptor_path = (self.root / ".cdad-execution" / "inbox"
                               / "RESULT.json")
            descriptor = json.loads(descriptor_path.read_text("utf-8"))
            self.assertEqual(
                (descriptor["execution_id"], descriptor["packet_id"],
                 [p["artifact_kind"] for p in descriptor["parts"]]),
                (self.execution_id, self.packet_id,
                 ["test-writer-role-report"]))
            staged = (self.root / descriptor["parts"][0]["staged_path"])
            self.assertEqual(staged.read_bytes(), FINAL_BYTES)
            self.assertEqual(self.effects()[2], [],
                             "recovery must not create a receipt")
            self.assertEqual(self.store.read_bytes(), store_before,
                             "the runtime store was written")

            self.ok(self.run_cli(
                RESULT_CLI, "receive", "--project-root", self.root,
                "--execution-context",
                self.root / ".cdad-execution" / "executions"
                / self.execution_id / "execution.json",
                "--packet", self.packet_dir() / "PACKET.md",
                "--request", self.packet_dir() / "REQUEST.json",
                "--descriptor", descriptor_path), "receive")
            results = (self.root / ".cdad-execution" / "runtime" / "results"
                       / self.execution_id / self.packet_id)
            self.assertTrue((results / "receipt.json").is_file())
            digest = hashlib.sha256(FINAL_BYTES).hexdigest()
            receipt = (results / "receipt.json").read_text("utf-8")
            kept = [p for p in results.rglob("*")
                    if p.is_file() and p.read_bytes() == FINAL_BYTES]
            self.assertTrue(
                digest in receipt or kept,
                "reception did not recover the identical bytes")

        def opt_in_control() -> None:
            self.new_project()
            self.write_store(self.native_turn())
            proc = self.record(recover=False)
            self.assertEqual(proc.returncode, 0, proc.stderr[-400:])
            self.assertEqual(envelope_of(proc).get("delivery"), "none")
            self.assertEqual(self.inbox(), {})

        cases.run("route C", lambda: route_case("C"))
        cases.run("route A", lambda: route_case("A"))
        cases.run("control without the switch", opt_in_control)
        cases.check()

    # -- A2 -------------------------------------------------------------------

    def test_recover_native_identity_contradiction_blocks(self) -> None:
        """A2 (PC-1, PC-5): another attempt, parent, agent, a child not
        strictly after `--since` or a foreign directory give
        `blocked + none + null`, exit 0, naming the key, with no effects."""
        cases = Cases()

        def other_attempt(turn: dict) -> None:
            turn["messages"][0]["data"]["text"] = self.dispatch_text(
                attempt=OTHER_ATTEMPT)

        def session(**values):
            return lambda turn: turn["session"].update(values)

        partitions = (
            ("another attempt", other_attempt, r"attempt"),
            ("another parent", session(parent_id="ses_stranger"), r"parent"),
            ("another agent", session(agent="cdad-architect"), r"agent"),
            ("not strictly after --since", session(time_created=T0),
             r"since|moment|time"),
            ("foreign directory",
             session(directory=str(self.base / "sibling")),
             r"project|directory"),
        )
        named: dict = {}
        for name, mutate, cause in partitions:
            def body(name=name, mutate=mutate, cause=cause) -> None:
                turn = self.native_turn()
                mutate(turn)
                self.write_store(turn)
                before = self.effects()
                try:
                    proc = self.record()
                    self.assert_surface(proc)
                    self.assert_blocked(proc, cause)
                    named[name] = diagnosis_of(proc, self.noise())
                    self.assert_unchanged(before)
                finally:
                    if self.effects() != before:
                        self.new_project()
            cases.run(name, body)

        def distinct() -> None:
            self.assertEqual(len(set(named.values())), len(partitions),
                             "each contradiction must name its own key")

        cases.run("a diagnosis per key", distinct)
        cases.check()

    # -- A3 -------------------------------------------------------------------

    def test_recover_native_unattributable_dispatch_refuses(self) -> None:
        """A3 (PC-1, PC-5): a stored dispatch that cannot be tied to the packet
        and one attempt delivers nothing, with a diagnosis. For an altered or
        different packet, or two identification blocks, the spec does not fix
        the outcome: a nonzero exit or `blocked` are both accepted."""
        cases = Cases()
        line = "CDAD native attempt: %s" % ATTEMPT
        evidence = (r"attempt",
                    r"missing|absent|\bno\b|not found|ambig|unique|duplicat"
                    r"|multiple|more than|exactly one")
        for name, lines in (("attempt line missing", []),
                            ("attempt line duplicated", [line, line])):
            def mutate(turn: dict, lines=lines) -> None:
                turn["messages"][0]["data"]["text"] = self.dispatch_text(
                    lines=lines)
            self.refusal_case(cases, name, mutate, *evidence)

        def altered() -> str:
            return self.dispatch_text().replace(
                '"packet_id": "%s"' % self.packet_id,
                '"packet_id": "%s-altered"' % self.packet_id)

        def different() -> str:
            body = self.render("C").replace(self.packet_id,
                                            "other-unit-red-001")
            return self.dispatch_text(body=body)

        def twice() -> str:
            return self.dispatch_text(body=self.render("C") + "\n"
                                      + self.render("C"))

        for name, build in (("altered packet", altered),
                            ("different packet", different),
                            ("two identification blocks", twice)):
            def body(build=build) -> None:
                text = build()
                self.assertNotEqual(text, self.dispatch_text(),
                                    "fixture: the dispatch was not mutated")
                self.write_store(self.native_turn(text))
                before = self.effects()
                try:
                    proc = self.record()
                    self.assert_surface(proc)
                    if proc.returncode == 0:
                        self.assert_blocked(
                            proc, r"packet|dispatch|identif|route|render")
                    else:
                        self.assertRegex(
                            diagnosis_of(proc, self.noise()),
                            r"(?is)packet|dispatch|identif|route|render")
                    self.assert_unchanged(before)
                finally:
                    if self.effects() != before:
                        self.new_project()
            cases.run(name, body)
        cases.check()

    # -- A4 -------------------------------------------------------------------

    def test_recover_native_incomplete_or_failed_child_never_delivers_earlier_answer(
            self) -> None:
        """A4 (PC-2, PC-5): without successful terminal completion of this one
        dispatch nothing is delivered, although an earlier assistant message
        holds text; the diagnosis names incomplete capture, failure or
        interruption."""
        cases = Cases()

        def final(turn: dict) -> dict:
            return turn["messages"][3]["data"]

        def finish_length(turn):
            final(turn)["finish"] = "length"

        def finish_missing(turn):
            del final(turn)["finish"]

        def no_final_message(turn):
            del turn["messages"][3]
            turn["parts"] = [p for p in turn["parts"]
                             if p["message_id"] != "msg_081"]

        def outcome(value: str):
            def mutate(turn):
                turn["session"]["idle_outcome"] = value
                turn["messages"][-1]["data"]["outcome"] = value
            return mutate

        def pending(turn):
            turn["session"].update(idle_outcome=None, time_idle=None)
            del turn["messages"][-1]

        def no_idle_row(turn):
            del turn["messages"][-1]

        def idle_before_last(turn):
            turn["messages"][-1]["seq"] = 40

        def no_session_completion(turn):
            turn["session"]["time_idle"] = None

        def no_message_completion(turn):
            del final(turn)["time"]["completed"]

        def later_user(turn):
            turn["messages"].append({
                "id": "msg_095", "seq": 95, "type": "user",
                "data": {"text": "one more thing",
                         "time": {"created": T0 + 95000}}})

        def later_unfinished_turn(turn):
            turn["messages"].append({
                "id": "msg_095", "seq": 95, "type": "assistant",
                "data": {"agent": AGENT, "content": [],
                         "time": {"created": T0 + 95000}}})

        def reused_child(turn):
            turn["messages"].insert(0, {
                "id": "msg_001", "seq": 1, "type": "user",
                "data": {"text": "a previous assignment",
                         "time": {"created": T0 + 1000}}})
            turn["messages"].insert(1, {
                "id": "msg_002", "seq": 2, "type": "assistant",
                "data": {"agent": AGENT, "content": [], "finish": "stop",
                         "time": {"created": T0 + 2000,
                                  "completed": T0 + 2500}}})
            turn["messages"].insert(2, {
                "id": "msg_003", "seq": 3, "type": "idle",
                "data": {"outcome": "succeeded",
                         "time": {"created": T0 + 3000}}})

        incomplete = r"incomplete"
        for name, mutate, cause in (
                ("finish=length", finish_length, incomplete),
                ("finish missing", finish_missing, incomplete),
                ("final message missing", no_final_message, incomplete),
                ("failed", outcome("failed"), r"fail"),
                ("interrupted", outcome("interrupted"), r"interrupt"),
                ("pending", pending, incomplete),
                ("no terminal idle row", no_idle_row, incomplete),
                ("idle before last assistant", idle_before_last, incomplete),
                ("no session completion time", no_session_completion,
                 incomplete),
                ("no message completion time", no_message_completion,
                 incomplete),
                ("later user message", later_user, incomplete),
                ("later unfinished turn", later_unfinished_turn, incomplete),
                ("reused child", reused_child, incomplete)):
            self.refusal_case(cases, name, mutate, cause)
        cases.check()

    # -- A5 -------------------------------------------------------------------

    def test_recover_native_unusable_text_refuses(self) -> None:
        """A5 (PC-3, PC-5): absent, empty, mixed, malformed or ambiguous final
        text is refused; no fragment is silently dropped."""
        cases = Cases()

        def keep(turn: dict, *kinds: str) -> None:
            turn["parts"] = [
                p for p in turn["parts"]
                if p["message_id"] != "msg_081" or p["data"]["type"] in kinds]

        def fragment(turn: dict, ordinal: int) -> dict:
            return next(p for p in turn["parts"]
                        if p["message_id"] == "msg_081"
                        and p["ordinal"] == ordinal)

        inline = [{"type": "text", "text": "".join(FRAGMENTS)}]

        def unchanged(turn):
            pass

        def no_rows(turn):
            keep(turn)

        def inline_only(turn):
            keep(turn)
            turn["messages"][3]["data"]["content"] = inline

        def inline_and_parts(turn):
            turn["messages"][3]["data"]["content"] = inline

        def reasoning_and_tool_only(turn):
            keep(turn, "reasoning")
            turn["parts"].append({"id": "prt_tool", "message_id": "msg_081",
                                  "ordinal": 1,
                                  "data": {"type": "tool", "name": "read"}})

        def empty_text(turn):
            keep(turn, "reasoning", "text")
            for ordinal in (1, 2, 3):
                fragment(turn, ordinal)["data"]["text"] = ""

        def broken_json(turn):
            fragment(turn, 2)["data"] = '{"type":"text","text":'

        def text_absent(turn):
            del fragment(turn, 2)["data"]["text"]

        def text_not_string(turn):
            fragment(turn, 2)["data"]["text"] = 5

        def duplicated_ordinal(turn):
            fragment(turn, 2)["ordinal"] = 1

        self.refusal_case(cases, "no session_part table", unchanged,
                          r"session_part", part_table=False)
        unreadable = r"\btext\b|session_part|\bpart\b|fragment"
        broken = r"malformed|invalid|string|json|missing"
        for name, mutate, causes in (
                ("no rows", no_rows, (unreadable,)),
                ("inline only", inline_only, (r"inline|session_part",)),
                ("inline and parts", inline_and_parts,
                 (r"inline|ambig|mixed|both",)),
                ("reasoning and tool only", reasoning_and_tool_only,
                 (unreadable,)),
                ("empty text", empty_text, (r"empty|no text",)),
                ("broken JSON fragment", broken_json, (unreadable, broken)),
                ("text absent", text_absent, (unreadable, broken)),
                ("text not a string", text_not_string, (unreadable, broken)),
                ("duplicated ordinal", duplicated_ordinal,
                 (r"ordinal|ambig",))):
            self.refusal_case(cases, name, mutate, *causes)
        cases.check()

    # -- A6 -------------------------------------------------------------------

    def test_recover_native_retry_never_overwrites(self) -> None:
        """A6 (PC-4): an identical repeat, a repeat after the stored text
        changed and another attempt id for the same child leave the ledger and
        the staged part bytes as the first recovery wrote them. The exit code
        of an identical repeat is not fixed and not asserted."""
        turn = self.native_turn()
        self.write_store(turn)
        self.recovered(self.record())
        ledger, parts = self.effects()[0], self.parts_staged()
        self.assertEqual(sorted(ledger), [ATTEMPT])
        self.assertEqual(list(parts.values()), [FINAL_BYTES])

        def kept(label: str) -> None:
            self.assertEqual(self.effects()[0], ledger,
                             "%s: the attempt ledger changed" % label)
            self.assertEqual(self.parts_staged(), parts,
                             "%s: staged part bytes changed" % label)
            self.assertEqual(self.effects()[2], [],
                             "%s: a receipt appeared" % label)

        self.assert_surface(self.record())
        kept("identical repeat")

        changed = json.loads(json.dumps(turn))
        next(p for p in changed["parts"]
             if p["data"].get("text") == FRAGMENTS[2]
             )["data"]["text"] = "REWRITTEN ending"
        self.write_store(changed)
        self.assert_surface(self.record())
        kept("store text changed")

        self.write_store(turn)
        proc = self.record(attempt=OTHER_ATTEMPT)
        self.assert_surface(proc)
        self.assertNotEqual(envelope_of(proc).get("delivery"), "staged",
                            "the child was associated with a second attempt")
        self.assertRegex(diagnosis_of(proc, self.noise()), r"(?i)attempt")
        kept("another attempt id")

    # -- A7 -------------------------------------------------------------------

    def test_recover_native_unavailable_or_invalid_leaves_no_effects(
            self) -> None:
        """A7 (PC-5, PC-6): when recovery is impossible it exits nonzero with
        the cause and records nothing (never attempt-only or explicit-byte
        success). The locked-store limit (120 s process timeout) is a liveness
        check, not a performance bound."""
        cases = Cases()
        config = self.write_config()

        def case(name: str, causes: tuple, *extra, setup=None, store=None,
                 **options) -> None:
            def body() -> None:
                self.write_config()
                self.write_store(self.native_turn(), **(store or {}))
                holder = setup() if setup else None
                before = self.effects()
                try:
                    self.assert_refused(self.record(*extra, **options),
                                        before, *causes)
                finally:
                    if holder is not None:
                        holder.rollback()
                        holder.close()
                    if self.effects() != before:
                        self.new_project()
            cases.run(name, body)

        def lock() -> sqlite3.Connection:
            db = sqlite3.connect(str(self.store), isolation_level=None)
            db.execute("BEGIN EXCLUSIVE")
            return db

        native = self.base / "explicit.md"
        native.write_bytes(FINAL_BYTES)

        case("no runtimes.json", (r"config|runtimes",),
             setup=lambda: config.unlink())
        case("invalid JSON", (r"json|config|runtimes",),
             setup=lambda: config.write_text("{not json") and None)
        case("no store", (r"store|sessions_db|database|unavailable",),
             setup=lambda: self.store.unlink())
        case("incompatible schema", (r"schema|column|incompatible|unsupported",),
             store={"message_data": False})
        case("locked store", (r"lock|busy|timeout|timed out|unavailable",),
             setup=lock)
        case("another runtime", (r"runtime|unsupported",), runtime="otherrt")
        case("missing --session", (r"session",), session=None)
        case("missing --parent", (r"parent",), parent=None)
        case("missing --since", (r"since",), since=None)
        case("combined with --native-result",
             (r"native.result", r"recover|exclusive|not allowed|combin|both"),
             "--native-result", native)
        cases.check()

    # -- A8 -------------------------------------------------------------------

    def test_recover_native_respects_suspension_and_continuity(self) -> None:
        """A8 (PC-6): a suspended unit, or an open continuity chain with a
        missing or stale `--continuity-attempt`, rejects recovery before any
        effect; the current attempt number recovers."""
        cases = Cases()

        def suspended() -> None:
            self.new_project()
            self.write_store(self.native_turn())
            self.ok(self.run_cli(
                PACKET_CLI, "suspend-unit", "--project-root", self.root,
                "--feature", FEATURE_ID, "--reason", "021-004 fixture"),
                "suspend-unit")
            before = self.effects()
            # The existing admission decides: same refusal as without the
            # switch, so it precedes any recovery step.
            existing = self.record(recover=False)
            self.assertNotEqual(existing.returncode, 0, "fixture: suspension")
            proc = self.record()
            self.assert_refused(proc, before)
            self.assertEqual(diagnosis_of(proc, self.noise()),
                             diagnosis_of(existing, self.noise()))

        def continuity() -> None:
            self.new_project()
            self.write_store(self.native_turn())
            update = self.base / "begin.json"
            update.write_text(json.dumps({
                "packet_id": self.packet_id, "attempt": 1,
                "goal": "021-004 fixture",
                "decisions": [{"decision": "d", "rationale": "r"}],
                "uncertainties": [], "next_action": "recover",
                "references": []}), encoding="utf-8")
            self.ok(self.run_cli(
                CONTINUITY_CLI, "begin", "--project-root", self.root,
                "--execution-context",
                self.root / ".cdad-execution" / "executions"
                / self.execution_id / "execution.json",
                "--update", update, "--json"), "continuity begin")
            for extra in ((), ("--continuity-attempt", "2")):
                before = self.effects()
                self.assert_refused(self.record(*extra), before,
                                    r"continuity|continuidad")
            self.recovered(self.record("--continuity-attempt", "1"))

        cases.run("suspended unit", suspended)
        cases.run("missing or stale continuity attempt", continuity)
        cases.check()


    # -- result review round 1 (B1, O1) ----------------------------------------

    def test_recover_native_refuses_anything_past_the_dispatch_answer(
            self) -> None:
        """Review B1 (PC-2, PC-5): the dispatch is answered by one turn closed
        by one terminal idle. A later turn after that idle, even without a
        second user row, or a row between the last assistant message and the
        idle, is incomplete capture: no later text replaces the answer and
        nothing is recorded."""
        cases = Cases()

        def row(seq: int, kind: str, data: dict) -> dict:
            data = dict(data, time={"created": T0 + seq * 1000})
            return {"id": "msg_%03d" % seq, "seq": seq, "type": kind,
                    "data": data}

        def later_turn(turn: dict) -> None:
            answer = row(93, "assistant", {
                "agent": AGENT, "content": [], "finish": "stop"})
            answer["data"]["time"]["completed"] = T0 + 93500
            turn["messages"] += [
                answer, row(99, "idle", {"outcome": "succeeded"})]
            turn["parts"].append({
                "id": "prt_later", "message_id": "msg_093", "ordinal": 0,
                "data": {"type": "text", "text": "SECOND TURN: noted."}})
            turn["session"]["time_idle"] = T0 + 100000

        def synthetic_turn(turn: dict) -> None:
            later_turn(turn)
            turn["messages"].insert(
                -2, row(91, "synthetic", {"text": "wake up"}))

        def row_before_idle(turn: dict) -> None:
            turn["messages"].insert(
                -1, row(85, "shell", {"command": "true", "output": ""}))

        for name, mutate in (
                ("later turn without trigger row", later_turn),
                ("later turn after a synthetic row", synthetic_turn),
                ("row between answer and terminal idle", row_before_idle)):
            self.refusal_case(cases, name, mutate, r"incomplete")
        cases.check()

    def test_recover_native_refuses_null_part_ordinal(self) -> None:
        """Review O1 (PC-3, PC-5): a text part without an ordinal has no
        unambiguous position, so nothing is staged."""
        turn = self.native_turn()
        next(p for p in turn["parts"]
             if p["data"].get("text") == FRAGMENTS[2])["ordinal"] = None
        self.write_store(turn)
        before = self.effects()
        self.assert_refused(self.record(), before, r"ordinal")

    # -- 021-008 (PC-5, PC-6, PC-7) ---------------------------------------------

    def assert_delivered_exactly(self) -> None:
        self.assertEqual(sorted(self.records()), [ATTEMPT])
        self.assertEqual(list(self.parts_staged().values()), [FINAL_BYTES])
        self.assertEqual(self.effects()[2], [], "a receipt appeared")

    def assert_rejected(self, proc: subprocess.CompletedProcess,
                        before: tuple, cause: str) -> None:
        """Controlled non-success (nonzero or `blocked`), no effects."""
        self.assert_surface(proc)
        if proc.returncode == 0:
            self.assert_blocked(proc, cause)
        else:
            self.assertRegex(diagnosis_of(proc, self.noise()),
                             "(?is)" + cause)
        self.assert_unchanged(before)

    def test_recover_native_constrained_output_keeps_exact_text_and_readable_envelope(
            self) -> None:
        """021-008 PC-5: without it, a valid recovery under ASCII output
        crashes, possibly after registering and staging."""
        cases = Cases()

        def case(route: str, json_output: bool) -> None:
            self.new_project()
            self.write_store(self.native_turn(self.dispatch_text(route)))
            proc = self.record(json_output=json_output,
                               extra_env={"PYTHONIOENCODING": "ascii"})
            if json_output:
                self.recovered(proc)
            else:
                self.assert_surface(proc)
                self.assertEqual(proc.returncode, 0, "recovery failed: %s"
                                 % (proc.stderr or proc.stdout)[-500:])
                for value in ("completed", "staged", ATTEMPT, CHILD):
                    self.assertIn(value, proc.stdout)
            self.assert_delivered_exactly()

        for route in ("A", "C"):
            for json_output in (True, False):
                cases.run("route %s, %s" % (
                    route, "--json" if json_output else "plain text"),
                    lambda: case(route, json_output))
        cases.check()

    def test_recover_native_unencodable_final_text_is_diagnosed_without_effects(
            self) -> None:
        """021-008 PC-6: without it, bad final text gives a traceback or an
        altered substitute is delivered."""
        cases = Cases()

        def case(route: str) -> None:
            self.new_project()
            turn = self.native_turn(self.dispatch_text(route))
            next(p for p in turn["parts"]
                 if p["data"].get("text") == FRAGMENTS[2]
                 )["data"]["text"] = "lone surrogate \ud800 here"
            self.write_store(turn)
            before = self.effects()
            self.assert_rejected(self.record(), before,
                                 r"encod|utf-?8|surrogate|unicode")

        for route in ("A", "C"):
            cases.run("route %s" % route, lambda: case(route))
        cases.check()

    def test_recover_native_unencodable_dispatch_text_by_route(self) -> None:
        """021-008 PC-6: without it, route A gives a traceback, or inert
        trailing text loses a valid route C recovery."""
        cases = Cases()

        def route_a() -> None:
            self.new_project()
            body = self.render("A")
            middle = body.index("\n", len(body) // 2)
            body = body[:middle] + "\udcff" + body[middle:]
            self.write_store(self.native_turn(
                self.dispatch_text("A", body=body)))
            before = self.effects()
            self.assert_rejected(
                self.record(), before,
                r"encod|utf-?8|surrogate|unicode|packet|dispatch|render|route")

        def route_c() -> None:
            self.new_project()
            self.write_store(self.native_turn(
                self.dispatch_text("C") + "inert trailing note \udcff\n"))
            self.recovered(self.record())
            self.assert_delivered_exactly()

        cases.run("route A, inside the compared body", route_a)
        cases.run("route C, inert trailing text only", route_c)
        cases.check()

    def test_recover_native_concurrent_commit_never_mixes_states(self) -> None:
        """021-008 PC-7: without it, a text written after the child stopped
        being eligible is delivered as successful. One writer commit (new final
        text and ineligible session, atomically) runs right before the message
        read or the part read. Staging the original bytes or refusing without
        effects is coherent. A hook that does not fire is a fixture error."""
        hook_dir = self.base / "hook"
        hook_dir.mkdir()
        (hook_dir / "sitecustomize.py").write_text(INTERLEAVE_HOOK,
                                                   encoding="utf-8")
        cases = Cases()

        def case(journal: str, table: str) -> None:
            self.new_project()
            turn = self.native_turn()
            out = self.base / ("writer-%s-%s" % (journal, table))

            # Control: this store recovers when nothing writes concurrently.
            self.write_store(turn, journal_mode=journal)
            self.recovered(self.record())
            self.assert_delivered_exactly()
            self.new_project()
            turn = self.native_turn()
            self.write_store(turn, journal_mode=journal)

            before = self.effects()
            proc = self.record(extra_env={
                "PYTHONPATH": str(hook_dir),
                "CDAD_TEST_HOOK_STORE": str(self.store),
                "CDAD_TEST_HOOK_TABLE": table,
                "CDAD_TEST_HOOK_OUT": str(out),
                "CDAD_TEST_HOOK_PART": json.dumps(
                    {"type": "text", "text": LATER_TEXT})})
            if not out.exists():
                raise RuntimeError("fixture: the hook never fired (%s, %s): "
                                   "%s" % (journal, table, proc.stderr[-400:]))
            writer = out.read_text(encoding="utf-8")
            allowed = ("committed",) if journal == "wal" else (
                "committed", "locked")
            if writer not in allowed:
                raise RuntimeError("fixture: writer outcome %r (%s, %s)"
                                   % (writer, journal, table))
            self.assert_surface(proc)
            staged = list(self.parts_staged().values())
            result = envelope_of(proc)
            print("021-008 PC-7 journal=%s before=%s writer=%s exit=%d "
                  "delivery=%s" % (journal, table, writer, proc.returncode,
                                   result.get("delivery")))
            if result.get("delivery") == "staged":
                self.assertEqual(
                    staged, [FINAL_BYTES],
                    "mixed success (writer %s): eligibility of the earlier "
                    "state, text of the later one: %r" % (writer, staged))
                self.recovered(proc)
                self.assert_delivered_exactly()
            else:
                self.assert_rejected(proc, before, r"\S")

        for journal in ("wal", "delete"):
            for table in ("session_message", "session_part"):
                cases.run("%s, writer before %s read" % (journal, table),
                          lambda: case(journal, table))
        cases.check()


if __name__ == "__main__":
    unittest.main(verbosity=2)

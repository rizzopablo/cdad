## Role report — implementer review-fix (round 2 of 3), `021-008-technical-debt`

### Packet validation (Route C)
- `intake` on the verbatim received dispatch:
  `{"schema_version": 1, "validation": "structural-dispatch", "route": "C", "packet_id": "021-008-technical-debt-implementer-review-fix-001", "execution_id": "exec-021-008-technical-debt-001", "project_root": "<repo>", "methodology_dir": "docs"}`
- `validate-request` and `validate-packet`: rc 0.
- Full `render` matched `PACKET.md` byte for byte; `render --route C` matched the identification block; spec sha256 `606f90b8…7d119` matched.

### Findings verified and fixed
- **O1** confirmed at the previous HEAD: `_report_envelope` always escaped (`ensure_ascii=True` / `ascii()`). Now it prints the natural form when `sys.stdout.encoding` represents the rendered text (tested with `text.encode(encoding)`), and falls back to ASCII escaping only on `UnicodeEncodeError`/`LookupError`, in both JSON and plain-text branches.
- **O2** confirmed: the adapter serialized `final_text` without validating UTF-8; a split surrogate pair would be merged by the JSON round trip. `_run_observe` now validates `recovery["final_text"].encode("utf-8")` before serializing the recovery JSON, and on failure writes a controlled diagnosis to stderr and returns 2 (record then exits non-zero with no staging or registration). The “JSON escapes are lossless” comment was corrected to state the real guarantee.
- O3 untouched (accepted residue, model field path unchanged). Tests and docs untouched.

### Modified files (write scope only: `skills/cdad-cycle/scripts`)
- `skills/cdad-cycle/scripts/cdad_dispatch.py` (+27/−6)
- `skills/cdad-cycle/scripts/cdad_delegate_opencode.py` (+14/−3)

Pre-existing `docs/.cdad-state.json` modification was left untouched and uncommitted.

### Diff
```diff
diff --git a/skills/cdad-cycle/scripts/cdad_delegate_opencode.py b/skills/cdad-cycle/scripts/cdad_delegate_opencode.py
@@ -2895,9 +2895,20 @@ def _run_observe(args: argparse.Namespace) -> int:
         except AdapterError as exc:
             sys.stderr.write(f"{exc}\n")
             return 2
-        # 021-008 PC-5/PC-6: ASCII-escaped JSON transports the exact recovered
-        # text (JSON escapes are lossless) under ANY output encoding, so a
-        # constrained stdout can never turn a valid recovery into a traceback.
+        # 021-008 PC-5/PC-6: ASCII-escaped JSON transports valid recovered text
+        # under ANY output encoding, so a constrained stdout can never turn a
+        # valid recovery into a traceback. The JSON round trip is lossless only
+        # for UTF-8-encodable text: a split surrogate pair across two parts
+        # would be merged into one character, so the final text is validated
+        # here, before serializing, and refused as a controlled diagnosis.
+        try:
+            recovery["final_text"].encode("utf-8")
+        except UnicodeEncodeError as exc:
+            sys.stderr.write(
+                "unusable text: the recovered final text cannot be encoded as "
+                f"UTF-8 (encoding problem, surrogates are not allowed): {exc}; "
+                "no delivery is recovered and nothing is registered or staged\n")
+            return 2
         sys.stdout.write(
             json.dumps(recovery, ensure_ascii=True, sort_keys=True) + "\n")
         return 0
diff --git a/skills/cdad-cycle/scripts/cdad_dispatch.py b/skills/cdad-cycle/scripts/cdad_dispatch.py
@@ -525,20 +525,41 @@ def _envelope(*, attempt: str | None, session: str | None, termination: str,
     }
 
 
+def _stdout_can_encode(text: str) -> bool:
+    """Whether the current stdout encoding represents `text` (021-008 PC-5)."""
+    encoding = getattr(sys.stdout, "encoding", None)
+    if not encoding:
+        return True
+    try:
+        text.encode(encoding)
+    except (UnicodeEncodeError, LookupError):
+        return False
+    return True
+
+
 def _report_envelope(envelope: dict[str, Any], *, as_json: bool) -> None:
     """021-008 PC-5: report the closed envelope under ANY output encoding.
 
-    JSON escapes non-ASCII (`ensure_ascii=True`) and the plain form renders
-    the ASCII `repr` (`ascii()`); both outputs stay pure ASCII, so a
+    The natural form is printed while `sys.stdout.encoding` can represent it
+    (a UTF-8 terminal shows the original characters); only when it cannot is
+    the output escaped to ASCII (`ensure_ascii=True` / `ascii()`), so a
     constrained stdout never fails after the attempt was registered or the
     result staged.
     """
     if as_json:
-        print(json.dumps(envelope, ensure_ascii=True, sort_keys=True))
+        text = json.dumps(envelope, ensure_ascii=False, sort_keys=True)
+        if not _stdout_can_encode(text):
+            text = json.dumps(envelope, ensure_ascii=True, sort_keys=True)
+        print(text)
         return
-    print(" ".join(
-        f"{key}={ascii(envelope[key])}" for key in cdad_delegate.OUTPUT_KEYS
-        if envelope.get(key) is not None))
+    text = " ".join(
+        f"{key}={envelope[key]!r}" for key in cdad_delegate.OUTPUT_KEYS
+        if envelope.get(key) is not None)
+    if not _stdout_can_encode(text):
+        text = " ".join(
+            f"{key}={ascii(envelope[key])}" for key in cdad_delegate.OUTPUT_KEYS
+            if envelope.get(key) is not None)
+    print(text)
```

### Commands and outputs
All pytest runs used the declared invocation `PYTHONDONTWRITEBYTECODE=1 timeout 590 python3 -m pytest -q -p no:cacheprovider`.

1) Four new 021-008 tests:
```
tests/test_021_004_native_result_recovery.py -k 'constrained_output or unencodable or concurrent_commit'
→ 4 passed, 10 deselected in 28.13s
PC-7 outcomes:
021-008 PC-7 journal=wal before=session_message writer=committed exit=0 delivery=staged
021-008 PC-7 journal=wal before=session_part writer=committed exit=0 delivery=staged
021-008 PC-7 journal=delete before=session_message writer=locked exit=0 delivery=staged
021-008 PC-7 journal=delete before=session_part writer=locked exit=0 delivery=staged
```
2) Full recovery module:
```
tests/test_021_004_native_result_recovery.py → 14 passed in 93.38s
```
3) Dispatch entry + write-ahead (required by packet):
```
tests/test_006_005_u1b_dispatch_entry.py tests/test_006_005_u6fix5_write_ahead.py → 28 passed in 82.69s
```
4) Additional proportional regression:
```
tests/test_003_002_t1_receive.py tests/test_006_005_u4_single_entry.py → 14 passed in 20.01s
```
Total executed selection: **56 passed**. **Suite completa no realizada** (feature inside epic 021; packet-declared selection only).

5) Manual checks — `PYTHONDONTWRITEBYTECODE=1 timeout 300 python3 /tmp/opencode/check_021008_reviewfix.py` → `MANUAL CHECKS: OK`
- O1 example 1, plain recovery in project under `España/` on UTF-8 stdout: rc 0, output shows `delivery_ref='/tmp/España-cdad-021008-…/project-1/.cdad-execution/inbox/RESULT.json'` and literal `—` in the diagnosis (JSON run also shows literal `España` and `—`).
- O1 example 2, ordinary `record`, no recovery, UTF-8 plain: rc 0, output shows `…(parent, moment, project) — the session comes from the store…` with literal em dash.
- O1 ASCII-constrained (`PYTHONIOENCODING=ascii`) plain and JSON recovery under `España/`: both rc 0 with pure-ASCII readable envelopes (`\xf1` / `\u00f1`, `\u2014`); JSON parses to `termination=completed`, `delivery=staged`.
- O2 split surrogate pair (part `split \ud83d` + next `\ude00 end`): rc 1, no traceback, effects unchanged; stderr: `cdad_dispatch: the native result recovery observation is unavailable and nothing was registered or staged: the runtime module cdad_delegate_opencode.py answered '--observe' with rc=2: unusable text: the recovered final text cannot be encoded as UTF-8 (encoding problem, surrogates are not allowed): 'utf-8' codec can't encode characters in position 6-7: surrogates not allowed; no del…`

### Commit
`8a67df7b5bdc5e9118ede00f7bf48b78ce8c7233` — `fix(021-008): restore UTF-8 envelope output and refuse split surrogates (O1, O2)`
Contains exactly the two scripts (2 files changed, +41/−9). Not pushed; no branches, install or epic close.

### Risks / limits
- **Suite completa no realizada**: only the packet-declared modules plus the two remaining same-family modules were executed (56 tests); nothing claimed outside that selection.
- O1 escaping is whole-envelope per encoding check; under UTF-8 the natural characters are shown, under constrained encodings the entire output is ASCII-escaped. Semantic JSON values are unchanged.
- O2 validation is confined to the adapter’s recovery observation `final_text` before JSON serialization; stored `dispatch_text` behavior by route is unchanged (Route A controlled guard remains in `record`; Route C inert trailing text still recovers).
- Manual checks used disposable fixtures under `/tmp/opencode` created via the repository’s own test helpers (read-only import); no tests or docs were modified.
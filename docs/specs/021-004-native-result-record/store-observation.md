# Store observation — native OpenCode child (2026-12-23)

Orchestrator observation, recorded as technical evidence for the `021-004` draft review
and correction. Not a product artifact and not an approval.

**What was read.** The configured OpenCode session store
`<home>/.local/share/opencode/opencode.db` in read-only mode (`mode=ro`), without
writes, for the completed child session `<session>` created by the
native dispatch of `021-004-native-result-record-architect-draft-001` from the
orchestrator session `<session>`. OpenCode reported version `2.6.7`.

## Observed facts

1. **Session row (`session_v2`).** One row exists with `parent_id =
   <session>`, `agent = cdad-architect`,
   `directory = <repo-parent>` (an ancestor of the product root),
   `model = {"id":"gpt-6.3-astra","providerID":"openai","variant":"medium"}`,
   `time_created = 1797994020549` (`2026-12-23T02:47:00.549Z`),
   `time_idle = 1797994142859` (`2026-12-23T02:49:02.859Z`),
   `idle_outcome = succeeded`.
2. **Dispatch text (`session_message`, `type = user`, `seq = 4`).** `data.text` carries
   the complete dispatch the child received: the runtime's own subagent preamble line
   (`You are a subagent spawned by another session.`) appears twice, followed by the
   sent text, which contains the Route C identification block and the locator lines.
   The stored text is not byte-identical to the sent prompt because of that runtime
   preamble; Route C intake already admits inert preamble/trailing text.
3. **Assistant rows (`session_message`, `type = assistant`).** Ten rows exist
   (`seq` 7, 15, 23, 31, 39, 47, 55, 63, 71, 81). Every row's `data.content` is `[]`.
   Nine carry `finish = tool-calls`; `seq = 81` (`msg_2a0cc348d001P6ZCKqClb6LDgl`) carries
   `finish = stop`. The last assistant text is **not** in
   `session_message.data.content[].text` on this store version.
4. **Parts (`session_part`).** Assistant content lives in `session_part` rows keyed by
   `message_id`, ordered by `ordinal`. The final assistant message has a `reasoning`
   part (ordinal 0) and a `text` part (ordinal 1) whose `data` JSON is
   `{"type":"text","text": <final text>}`. That text is 14,794 characters / 14,832 UTF-8
   bytes; `sha256 = 4534fa477e0d779385096ec70a45c711a905ffa7faaf3129a390ce2f212d3903`.
   Earlier assistant messages have only `tool`/`reasoning` parts; the final text appears
   once, in the `text` part of the last assistant message. That digest equals the staged
   part received through the explicit `--native-result` path for this packet.
5. **Terminal evidence.** After the last assistant row, `session_message` has
   `seq = 89`, `type = idle`, `data.outcome = succeeded`; the row's `time_idle` is
   later than the last assistant `time.completed`. No further message follows it.
6. **Attempt line observed (draft-002).** The next native dispatch of this feature
   (`021-004-native-result-record-architect-draft-002`, child
   `<session>`, agent `cdad-architect`, parent
   `<session>`) carried the inert line
   `CDAD native attempt: 021-004-native-result-record-architect-draft-002-a1` in its
   preamble. In the stored user row (`session_message`, `seq = 4`, 1,253 characters),
   the runtime preamble line appears twice, then that attempt line, then the Route C
   identification and locator lines. The child row reports `idle_outcome = succeeded`,
   `time_created = 1797994525672` and `time_idle = 1797994630819`; the last assistant
   message has `finish = stop`, empty inline content and a `session_part` reasoning
   row before its single `text` part (19,583 characters). This confirms the attempt
   line survives in the stored dispatch text within the same observed version and
   layout as fact 2.

## Consequences to check in the specification

- The existing `_last_assistant_text` helper in
  `skills/cdad-cycle/scripts/cdad_delegate_opencode.py` reads
  `session_message.data.content[].text`; on the observed store it would find no text.
  Recovery for this store version must read the final assistant message's text part in
  `session_part` (ordered by ordinal) and must not mix in reasoning/tool parts or earlier
  assistant messages.
- Completion evidence exists as `session_v2.idle_outcome = succeeded`, `time_idle`, and a
  terminal `idle` message after the last assistant message. Whether a later message
  exists is observable there.
- The stored user text includes a runtime preamble before the dispatch; validating the
  stored dispatch against the packet must accept the same inert preamble that Route C
  intake admits, and must still require the unique attempt line.

## Limits

Two child sessions (facts 1–5 and fact 6) on one OpenCode version (2.6.7, server mode)
in this project layout.
It is evidence for the representation this session observed, not a compatibility claim
for other versions, standalone mode, or unrecorded upstream content. No store writes,
no service control and no installation were involved.

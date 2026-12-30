# Result review: 021-002-focused-route

**Object:** `2c6c2241` (`README.md:265–327`) and the comparison in `docs/specs/021-002-focused-route/closure.md`
**Contract:** `spec.md`, sha256 `4f92f593…c837` (matches)
**Family and round:** result, round 1 of 2, initial assessment
**Verdict:** **No blocking findings.** PC-1 to PC-7 are supported within the limits the spec declares. There are two optional findings, and neither continues the correction loop. This is not an approval.

## Blocking findings

None.

## Optional findings

**O1. The recorded commands reproduce the total, not the breakdown.**
`Verdict: OPTIONAL` · `Bucket: h` · Nit · Axis: correctness
**Location:** `closure.md`, "Commands" and "How to read it"

- **Evidence:** the first command ends in `wc -l`, so it prints only `10`. The comparison also classifies those packets by type (two drafts, two draft reviews and so on). The text also leaves out two limits from the spec: packet IDs do not count every runtime attempt, and the file count excludes state and packet internals.
- **Consequence:** a reader must alter the command to check the breakdown. The figures are correct, and the closing disclaimer already rules out claims about retries and total records.
- **Suggestion:** when adding the closing facts, drop `| wc -l`, paste the ten IDs and add one sentence with those limits.

**O2. The section is dense for a "short declaration".**
`Verdict: OPTIONAL` · `Bucket: m` · Nit · Axis: readability
**Location:** `README.md:274–327`

- **Evidence:** the commit adds 64 lines, mostly five long bullets. Entry conditions and exclusions share one paragraph. The fourth bullet summarizes responsibilities that `stage-3-tdd.md` owns.
- **Consequence:** the entry decision is slower to scan, and the summary could drift from its source. Today it matches the source, links to it, and carries content that PC-4 requires.
- **Suggestion:** if the section is edited again, split "Enter when" from "Do not enter when". This does not justify a correction round.

## Promise A: entering and leaving the route (PC-1, PC-2)

**Category:** supported within declared limits.

| Case | Decision from the README | Basis |
|---|---|---|
| Local executable defect with known cause, identified consumers, unchanged contract and reproducible failure | **Enters** | "Entry and exclusions" admits executable corrections on the same terms. The reproducible failure supplies the verification method. Approval of the choice and the specification is still needed (`:267–272`). |
| Small executable change to a shared permission rule | **Excluded** | Changes to "permissions or shared contracts exclude entry". Size is not a criterion. Trivial calibration and the other modes stay available. |
| First fix reveals an unidentified consumer that needs a changed contract | **Stops and returns to discovery** | See the breakdown below. |

For the third case, "Records, stop triggers and return" settles each required element:

- **Trigger:** a discovered exclusion (unknown impact, or a shared contract change) and expanding scope.
- **Record:** the trigger goes in the existing unit and approval records.
- **Retained:** valid evidence and outstanding obligations.
- **Resumption stage:** the "earliest affected stage". This is discovery, because the entry condition of identified consumers and sufficient discovery no longer holds. The specification is revised after that.
- **Approval:** renewed because the contract changes, with no resumption without sufficient authority.

None of the three decisions depends on estimating effort.

## Promise B: savings and safeguards (PC-3 to PC-5)

**Category:** supported within declared limits.

| README statement | Canonical source | Result |
|---|---|---|
| Short dialogue, consultation only if warranted, compact specification | `stage-2-specification.md` §"Variants by size" | Consistent; approval remains |
| Draft review kept by default; explicit owner exemption with four fields | Same file, §"Draft review sub-phase", "The exemption's declared form" | Consistent; never credited as performed |
| Executable, semantic-only and mixed routing | `stage-3-tdd.md` §"Routing by verification method" | Consistent |
| Fixed acceptance oracle and audit route for existing tests | Same file, "Acceptance is fixed before production" and the POST-AUDIT route | Consistent |
| Proportional regression | README §"Evidence cadence for this repository" | Referenced, not duplicated |
| Bounded rounds and contextual re-review | `bounded-review-cycles.md` §1 | Consistent |

**Gates traced:**

- **Executable fix:** approved choice and compact specification → draft review or recorded exemption → approval → AUDIT / POST-AUDIT where applicable → genuine RED by the test-writer → GREEN by a separate implementer → proportional regression → independent result review → acceptance and closure.
- **Mixed correction:** the executable part follows that path. The semantic part is produced against approved sources and reviewed in context. Corrections to the semantic part get a contextual re-review. Neither part closes the other.

Every reduction removes conditional work only. Test ownership, regression, contextual verification and approval remain intact.

## Promise C: the comparison (PC-6, PC-7)

**Category:** supported within declared limits.

- **Observed counts:** at `c99c091a` I get 10 distinct packet IDs with the stated breakdown, and 7 tracked files.
- **Scenario arithmetic:** 5 dispatches and 4 artifacts are correct. An exemption gives 4 and 3, and the approval record stays.
- **The five extra dispatches:** four come from corrections and one from the added surface. This agrees with the `021-001` closure, which attributes `review-3.md` to the pointer.
- **Qualifications:** `021-001` is declared not retrospectively eligible. The example is not extended to executable work, and no measured or causal saving is claimed.
- **Placement:** the comparison is in `closure.md`, not in the README. Its missing closing facts are not a finding, as instructed.

## Invariant and project consistency

- **Product diff:** confined to 64 added lines in `README.md`. From `5fb00ec1` to `HEAD`, the only other changes are under `docs/`: state, epic execution record and unit records.
- **`docs/systemPatterns.md`:** I found no contradiction.
  - `:211–212` keeps inline execution as a last resort, and the README does not present it as a shortcut.
  - `:650` covers formal corrections to a presentation, which is a different matter.
  - `:848–851` points to the evidence cadence, which is unchanged.
- **`CDAD_metodologia.md:956, 2784–2788`:** compatible. Trivial work keeps a written specification and a proportional review.
- **Current decisions:** I found no conflict with the reviewer-relevant rows, including ADR-011, ADR-042 and ADR-044.
- **Security and performance:** no executable surface changed, so there is nothing to report on these axes.

**FYI, outside this change:** ADR-037, 038, 039 and 045 exist in `docs/adr/` but have no row in the current decisions table. They are also missing from its list of excluded ADRs. I did not check their status. This predates the unit and does not affect its acceptance.

## Abstentions

- **Future compliance and real savings:** guidance cannot prove either, and the spec declares both limits.
- **Implementer isolation:** I checked the commit and its scope, not the runtime separation of that session.
- **Closing facts and Memory Bank update:** they do not exist yet, so I did not review them.

## Evidence

- **Intake:** manual route C check. `render … | cmp - PACKET.md` was identical, and the `render --route C` identification matches the received one by visual comparison. I did not run automated `intake` because I had no verbatim file of the received message.
- **Baseline commands:**
  - `git show c99c091a:docs/.cdad-state.json | grep -o '"packet_id": "021-001-[^"]*"' | sort | uniq -c`: 10 distinct IDs
  - `git ls-tree --name-only c99c091a:docs/specs/021-001-evidence-cadence`: 7 files
- **Focused regressions:** `python3 -B -m pytest -q -p no:cacheprovider` on the five modules in spec §4: **23 passed in 2.50 s**.
- **Structural checks:**
  - `python3 -B scripts/cdad-doctrine-check.py --quiet`: rc=0
  - `python3 -B scripts/cdad-suite.py validate`: rc=0 (inventory, not test execution)
  - `git diff --check 2c6c2241~1 2c6c2241`: rc=0
- **Limit:** `suite completa no realizada`, as instructed. These checks do not establish semantic fidelity; that conclusion comes from the contextual review above.
- **Digests examined:** README `9b41a926…7c03`, closure `943fc97f…b7d6`.
- **Modified files:** none in the repository. `docs/.cdad-state.json` was already modified when I started. A mistyped first render command left an empty temporary file, `/tmp/opencode/r021.md`.
- **Commit:** none by this role. HEAD examined: `6c4d7a36`.

## Next step

O1 and O2 need only a disposition. No correction or re-review is required for the examined bytes, so round 2 is not opened. O1 can be handled when the closing facts are added.
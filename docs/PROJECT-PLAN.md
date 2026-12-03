# Field Inspection Sync

Phase 1 of [the program](https://github.com/jortega0033/field-inspection-sync/issues/8). This is a specification for the implementation tickets. The local scaffold is available now.

## Product requirements

| User need | First-release behavior | Evidence |
| --- | --- | --- |
| Record a finding without a connection | Save status and notes in a local replica | A restarted replica shows the same saved dot and value |
| Share work between disconnected crews | Move a versioned exchange file between replica stores | The same accepted operations yield the same digest in any delivery order |
| See and resolve a disagreement | Show both edits with their origin and save a resolution | The new write covers both selected dots and both crews see it after exchange |

## Technical design

### Runtime and boundaries

Python 3.12 standard library serves local HTML and JavaScript to Chrome on 127.0.0.1. The engine is a pure Python library used by the local HTTP adapter and the verification entry point. SQLite stores the operation set and pending dependencies. Replicas use separate local databases.

Phase 1 supports three fictional replicas per inspection, 200 checklist rows and 2,000 operations. A technician copies an exchange file by hand. Live sync, attachments and operation deletion are later work.

### Core method

1. Give each operation a dot of replica key and consecutive sequence. Its causal vector records the closed prefixes visible when editing. A replica can store a validated operation that arrives early, but exposes it only when each implied dependency and its preceding local dot are applied. Scan ready dots in replica and sequence order until no new dot can be applied.
2. For each field keep the set of maximal writes under causal dominance. A new write drops only writes covered by its context. Concurrent writes of different values stay visible. A resolution is an ordinary write whose context covers the displayed alternatives. A late concurrent write can therefore reopen a conflict.
3. Validate every bounded bundle before committing, including identity collisions and cycles in known dependencies. When a later bundle would close a cycle with pending operations, reject the arriving bundle, expose the pending reason, and leave the previously accepted set intact. A same-dot identical operation is a duplicate. Apply valid imports in one transaction and canonically sort materialized fields and dots. Exclude timestamps and import order from the state hash.

### Data contracts

- Operation has inspection key, replica key, sequence, seen vector, finding key, field and typed value. First sequence is 1, own seen count must be sequence minus one.
- Bundle has schema version, inspection key, declared replica set and a canonical array of operations. It travels as UTF-8 JSON.
- View has sorted finding rows, ordered visible values with their dots, pending dependencies and a digest over the materialized rows. Inspections start from the same immutable template digest.

### Local workflow and failure boundaries

Open two local replicas, edit the same status on both, copy their bundles, pick the final status, restart and export the handover digest. Report validation as a field or operation error with a stable code. Validate an entire proposed write before publishing it. Use one transaction for related rows. Check a revision identifier on edits that replace a saved plan, configuration or run. Bound request size and require same-origin writes. Serve static assets from a fixed list. Export a reproduction input and the result using stable ordering.

## Verification fixtures

These are expected results for the future engine. The tests will keep the expected outputs independent of its implementation.

1. Five operations are A1 setting status to needs work, B1 setting it to clear, C1 adding a note, A2 seeing A1 and B1 and setting status to recheck, and B2 seeing B1 and C1 and adding a note. Apply all 120 delivery orders. Pending early operations drain. Status has only A2. B2's note replaces C1's note.
2. Deliver A1 and B1 with neither in the other's context. Both status values remain. Deliver A2 after B1 only. A2 waits for A1, then replaces both.
3. Import a second identical copy of B1 and keep the count. Changing its value with the same dot rejects the entire bundle and leaves the digest and operation count unchanged.

All 120 orders of the five-operation fixture and 200 generated histories converge to the same state for the same operation set.

## Phase 1 epic

[Issue #1](https://github.com/jortega0033/field-inspection-sync/issues/1) lists the finish line. Estimated effort is 81 engineer hours.

1. Match the hand-computed visible fields in all 120 delivery orders of the five-operation fixture. For 200 seeded three-replica histories, duplicates and valid reordering yield the same final digest on each replica.
2. Keep concurrent values visible until a resolution sees both. Reject a bad bundle atomically and leave the original records and pending count intact after restart.
3. With Chrome offline, edit on two replicas, exchange bundles by file, resolve the conflict, restart both replicas and export the same materialized digest.
4. Run `python -m unittest discover -s tests` successfully on Linux and Windows with Python 3.12. Record the fixture totals and offline Chrome observations for the same revision.

| Order | Ticket | Depends on | Estimated hours |
| ---: | --- | --- | ---: |
| 1 | #2 IS-01 Define inspection and exchange contracts | The current scaffold | 12 |
| 2 | #3 IS-02 Apply causal edits and conflicts | #2 IS-01 | 15 |
| 3 | #4 IS-03 Persist imports and protect recovery | #2 IS-01 | 14 |
| 4 | #5 IS-04 Build the independent convergence runner | #3 IS-02 | 14 |
| 5 | #6 IS-05 Build the inspection and conflict UI | #3 IS-02, #4 IS-03 | 13 |
| 6 | #7 IS-06 Deliver the offline handoff workflow | #5 IS-04, #6 IS-05 | 13 |

IS-01 freezes operation and bundle shapes. IS-02 and IS-03 then proceed on separate modules. IS-04 can build the reference from the frozen contract while merge work runs. IS-05 joins the merge and store, and IS-06 joins the runner and browser exchange.

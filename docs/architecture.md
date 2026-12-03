# Architecture

Chrome calls the local HTTP adapter. The adapter serves a fixed set of browser files and translates requests into typed engine calls. The engine accepts plain values. Database transactions belong to the persistence layer. Tests and the future CLI call the same engine directly.

| Path | Ticket | Responsibility |
| --- | --- | --- |
| `field_inspection_sync/server.py` | IS-01 | Loopback entry point and static resource allowlist. |
| `field_inspection_sync/contracts.py` | IS-01 | Define inspection and exchange contracts. |
| `field_inspection_sync/merge.py` | IS-02 | Apply causal edits and conflicts. |
| `field_inspection_sync/replicas.py` | IS-03 | Persist imports and protect recovery. |
| `field_inspection_sync/oracle.py` | IS-04 | Build the independent convergence runner. |
| `field_inspection_sync/browser.py` | IS-05 | Build the inspection and conflict UI. |
| `field_inspection_sync/verification.py` | IS-06 | Deliver the offline handoff workflow. |

contracts parses bundles before the store opens its transaction. merge determines causal readiness and computes visible values. replicas persists the accepted set and derived prefix for each replica. The oracle in tests derives maximal dots independently. Chrome processes use separate loopback ports and databases so a handoff always travels through the exchange format.

The current entry point starts the server and serves the scaffold page. Each planned module names its implementation ticket. See the [phase 1 plan](PROJECT-PLAN.md) for payload fields and hand-worked cases.

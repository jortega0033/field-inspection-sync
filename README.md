# Field Inspection Sync

Field service inspection handoff. This repository contains a runnable scaffold, plans and tickets. The app still needs to be built.

## Run locally

Use Python 3.12. Start the server from the repository root and open http://127.0.0.1:8822/ in Chrome.

    python -m field_inspection_sync serve

In a second terminal run the smoke test.

    python -m unittest discover -s tests

The home page shows the current scaffold status and /health reports that the local server is up. Setup uses the Python standard library. The local browser page works offline.

## Program goal

Build a local inspection notebook from a causal operation format, conflict-preserving merge and durable exchange up to documented handover, snapshot compaction and scalable replay. Write the merge and replay rules in the project.

**Score.** Count distinct canonical final states across delivery schedules of the same accepted operation set. The target is one for each history.

| Phase | Content and finish line | Hours (rough) | Issue |
| --- | --- | ---: | --- |
| 1 | Exchange inspection changes and resolve a conflict offline. All 120 orders of the five-operation fixture and 200 generated histories converge to the same state for the same operation set. | 81 | [#1](https://github.com/jortega0033/field-inspection-sync/issues/1) |
| 2 | Long histories and checkpoints. Checkpoint and full replay match on 100 histories of 10,000 operations. | 87 | [#9](https://github.com/jortega0033/field-inspection-sync/issues/9) |
| 3 | Attachment exchange. Twenty interrupted exchanges retain all referenced blobs and flag unresolved references. | 85 | [#10](https://github.com/jortega0033/field-inspection-sync/issues/10) |
| 4 | Checklist version migration. Thirty upgrade cases preserve or explicitly map every existing finding. | 86 | [#11](https://github.com/jortega0033/field-inspection-sync/issues/11) |
| 5 | Partial peer exchange. A hundred partition schedules converge with no missing accepted edits. | 89 | [#12](https://github.com/jortega0033/field-inspection-sync/issues/12) |
| 6 | Site handover and portable backup. Ten multi-site restore cases reproduce the same findings, revisions and attachment digests. | 95 | [#13](https://github.com/jortega0033/field-inspection-sync/issues/13) |

Phase 1 is estimated at 81 engineer hours. The full program is estimated at 523 hours.

Read the [phase 1 plan](docs/PROJECT-PLAN.md), [architecture](docs/architecture.md) and [program issue](https://github.com/jortega0033/field-inspection-sync/issues/8). In an offline copy, use tickets/README.md to find the exported issues.

## Licence

MIT. See [LICENSE](LICENSE).

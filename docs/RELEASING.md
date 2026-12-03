# Releasing

The first product release completes [the phase 1 plan](PROJECT-PLAN.md). From a clean checkout run `python -m unittest discover -s tests`. Record the Python and Chrome versions, finish-line observations and the revision checked.

Start `python -m field_inspection_sync serve` and take Chrome offline before running the demo workflow. Compare the exported file with the plan's expected output. Add the verification record and changelog in the release pull request. The owner tags the checked revision.

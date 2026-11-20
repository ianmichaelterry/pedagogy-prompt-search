.PHONY: smoke corpus calibrate baselines search finaleval probe report site test

PY := uv run python
PS := uv run prompt-search

smoke:            ## M0: roster probe + one completion per role + ledger init
	$(PS) smoke

corpus:           ## M1: expansion + validation + manifest (idempotent)
	$(PS) corpus build

calibrate:        ## M2: judge calibration vs gold labels + agreement report
	$(PS) calibrate

baselines:       ## M3: Tier A score the 4 baselines + distillation
	$(PS) baselines

search:           ## M5: run one search method (METHOD=independent|hillclimb|qd_archive)
	$(PS) search --method $(METHOD)

finaleval:       ## M6: held-out Tier B on finalists + elites
	$(PS) finaleval

probe:            ## M6: generality probe (other subject models)
	$(PS) probe

report:           ## M7: aggregate + charts + report.md + dossier
	$(PS) report

site:             ## smevals build → site/
	$(PS) site

test:             ## unit + e2e stub dry run
	uv run pytest -q
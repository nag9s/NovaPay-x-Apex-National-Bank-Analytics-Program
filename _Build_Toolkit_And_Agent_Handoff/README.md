# Build Toolkit & Agent Handoff Source Project

This folder contains the **complete Python production source project** used to author, chart, reconcile, audit, and synchronize the 16-hour **NovaPay × Apex National Bank** and **CrestPay × Horizon Commerce** curriculum across GitHub and Google Drive.

## Start Here (Incoming Agents & Engineers)
1. Read [`AGENT_HANDOFF_CONTEXT.md`](./AGENT_HANDOFF_CONTEXT.md) for all Google Drive Folder/File IDs, Google Slides IDs, canonical `seed=42` Set-B single-source-of-truth metrics, and architecture notes.
2. Copy [`NEXT_AGENT_PROMPT.md`](./NEXT_AGENT_PROMPT.md) when starting a fresh AI agent session so the new agent inherits full context and audit rules cleanly.
3. Bootstrap the scripts into `/home/antigravity/work/` before executing:
   ```bash
   mkdir -p /home/antigravity/work
   cp -r /home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program/_Build_Toolkit_And_Agent_Handoff/* /home/antigravity/work/
   ```
4. Always run `/home/antigravity/.venv/bin/python /home/antigravity/work/final_end_to_end_audit.py` and `/home/antigravity/.venv/bin/python /home/antigravity/work/validate_repo_links.py` before committing or syncing to Drive.

## Contents
- `speaker_notes_lib/` — Structured `1-to-1` speaker-note modules (`155` notebook cells across `28` notebooks with parameter/argument/interpretation tables and `Graph / Visual Interpretation` rows for all `31` plots) driving HTML `<details>` drawers + `8` un-truncated Word companion manuals (`build_notebook_speaker_notes.py`, `upgrade_speaker_notes_lib.py`, `expand_mod2_preread.py`, `align_cells_and_checkpoints.py`, `sync_notes_to_drive.py`).
- `mod1_notes.py` – `mod7_notes.py` — Pure 4-paragraph verbatim read-aloud speaker notes for all `350` Google Slides (`update_gslides_final.py`, `export_all_7_decks.py`, `verify_gslides_deck.py`).
- `mod1_slides_*.py` – `mod7_slides_*.py` + `pptx_theme.py` — Deck slide specifications and PowerPoint theme helpers.
- `generate_master_charts.py`, `generate_mod1_charts.py` – `generate_mod7_charts.py`, `charts_mod1..7/`, `charts_master_fixed/`, `charts_p12/` — Reproducible high-DPI chart generators and source PNGs.
- `docx_theme.py`, `build_deep_coursebook_and_phase3.py`, `upgrade_*.py`, `reconcile_*.py`, `sync_all_drive_deliverables.py` — Word manual generators, exam reconciliation, and Drive document sync scripts.
- `final_end_to_end_audit.py`, `validate_repo_links.py`, `full_content_audit.py` — Zero-drift verification and link integrity suites.

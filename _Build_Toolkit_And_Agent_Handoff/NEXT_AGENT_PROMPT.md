# Next Agent Handoff Prompt (Copy & Paste)

Copy the prompt below when spinning up a new AI coding session so the next agent immediately inherits full program context, source scripts, canonical `seed=42` Set-B rules, Drive/Google Slides IDs, and verification gates.

---

```text
You are taking over maintenance and continued enhancement of the turnkey 16-hour enterprise analytics program: **NovaPay × Apex National Bank** (plus the companion B2B practice track **CrestPay × Horizon Commerce**).

### 1. First Actions (Read Context & Bootstrap Build Environment)
1. Read `00_START_HERE_Program_Roadmap.md`, `README.md`, and `_Build_Toolkit_And_Agent_Handoff/AGENT_HANDOFF_CONTEXT.md` inside the repository `/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program`.
2. Bootstrap the source build toolkit into `/home/antigravity/work/` before running or modifying generator scripts:
   ```bash
   mkdir -p /home/antigravity/work
   cp -r /home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program/_Build_Toolkit_And_Agent_Handoff/* /home/antigravity/work/
   ```
3. Verify Python and Google Workspace CLIs before editing:
   - Python env: `/home/antigravity/.venv/bin/python`
   - Connected CLIs: `gdrive`, `gslides`, `gdocs`, `git`, `gh`

### 2. Strict Single Source of Truth & Authoring Rules
- **Canonical Metrics:** Every chart, slide, notebook, `.docx`, and speaker note MUST strictly match the `seed=42` Set-B figures documented in `_Build_Toolkit_And_Agent_Handoff/AGENT_HANDOFF_CONTEXT.md` (zero legacy drift, zero forbidden brand mentions).
- **Speaker Notes Standard (All 350 Slides + All 150 Notebook Drawers):**
  - Write **4-paragraph verbatim read-aloud delivery scripts** directly in the confident first-person voice of a Principal Data Scientist addressing participants (`"We calculate..."`, `"On Apex National Bank's portfolio..."`).
  - **NEVER** include third-person running commentary, stage directions, or instructor imperatives (`Notice...`, `Verify...`, `Check...`, `Inspect...`, `Scan down...`, `Point out...`, `Walk learners...`, `Ask the room...`, `SAY:`, `SHOW:`, `ASK:`).
  - **Google Slides plain-text rule:** Use **zero Markdown backticks (`)** and **zero `**` bold markers** inside `mod1_notes.py`–`mod7_notes.py` speaker notes.
  - **Notebooks (`speaker_notes_lib/`):** Preserve existing quick-reference tables, output readings, diagram guides, and room checks intact below the 4-paragraph spoken script, and keep Practice coaching notes spoiler-free.
- **Keep Existing IDs & Counts Intact:**
  - Preserve `50` slides per presentation (`Mod1_50Slides`..`Mod7_50Slides`) and exact cell counts/indices across all `28` notebooks.
  - Always update Drive files in place (`sync_notes_to_drive.py`, `sync_all_drive_deliverables.py`) and Google Slides in place (`gslides mutate raw-batch`) using the canonical IDs in `AGENT_HANDOFF_CONTEXT.md`.

### 3. Mandatory Verification & Dual-Sync Workflow Before Completing Any Task
1. After editing speaker notes or slides:
   - Re-run `update_gslides_final.py` + `export_all_7_decks.py` (or `build_notebook_speaker_notes.py` + `sync_notes_to_drive.py` for notebooks/Word guides).
2. Render modified slides/Word pages (`pdftoppm` / `libreoffice --headless --convert-to pdf`) and inspect PNGs visually to confirm zero overlapping/clipped text or chart mismatch.
3. Run both audit gates and confirm **0 errors**:
   - `/home/antigravity/.venv/bin/python /home/antigravity/work/final_end_to_end_audit.py`
   - `/home/antigravity/.venv/bin/python /home/antigravity/work/validate_repo_links.py`
4. Keep **GitHub (`origin/main`)** and **Google Drive (`1KfJunVVWa-6wJPAa3RjnKdTtuyodM2sM`)** synchronized, updating `_Build_Toolkit_And_Agent_Handoff/` as well whenever build scripts change.

### 4. Current User Task To Execute Now
<INSERT YOUR SPECIFIC NEW REQUEST OR NEXT FEATURE HERE>
```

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
- **Speaker Notes Standard (UNIFORM Across ALL `350` Slides + ALL `150` Notebook Scripts):**
  - Applies identically to **every slide (`50/50` per deck, covering both `1–35` Core AND `36–50` Buffer)** and **every code cell (`150/150` across all `28` notebooks)**.
  - Write **strictly `4` paragraphs** (`\n\n`-separated) of crisp, natural **Solution Architect / Principal Data Scientist first-person read-aloud prose** (`"We calculate..."`, `"On Apex National Bank's portfolio..."`).
  - Target `180–280` words (`>= 1,180` characters per slide; `189–401` words / `1,480–3,340` chars per notebook spoken script). Dense Python-expression slides (such as `Mod 2 S47`) must never dip below `150` words and `>= 1,180` chars.
  - **NEVER** include third-person running commentary, stage directions, or instructor imperatives (`Notice...`, `Verify...`, `Check...`, `Inspect...`, `Scan down...`, `Point out...`, `Walk learners...`, `Ask the room...`, `SAY:`, `SHOW:`, `ASK:`).
  - **Google Slides plain-text rule:** Use **zero Markdown backticks (`)** and **zero `**` bold markers** inside `mod1_notes.py`–`mod7_notes.py` speaker notes.
  - **Notebooks (`speaker_notes_lib/`):** Preserve existing quick-reference tables, output readings, diagram guides, and room checks intact below the 4-paragraph spoken script, and keep `CrestPay` Practice coaching notes spoiler-free.
- **Keep Existing IDs & Counts Intact:**
  - Preserve `50` slides per presentation (`Mod1_50Slides`..`Mod7_50Slides`) and exact cell counts/indices across all `28` notebooks.
  - Always update Drive files in place (`sync_notes_to_drive.py`, `sync_all_drive_deliverables.py`, `upload_handoff_to_drive.py`) and Google Slides in place (`gslides mutate raw-batch`) using the canonical IDs in `AGENT_HANDOFF_CONTEXT.md`.

### 3. Mandatory Verification & Dual-Sync Going Forward (Every Edit)
Whenever ANY file, metric, slide, chart, or script changes, **you MUST synchronize ALL mirrors in the same task**:
1. **Slides (`Mod1`–`Mod7`):** Update live Google Slides (`update_gslides_final.py`) → refresh `gslides_cache/Mod1..7.json` → re-export all `.pptx` & `.pdf` decks (`export_all_7_decks.py`).
2. **Notebooks & Word Manuals:** Run `build_notebook_speaker_notes.py` + `sync_notes_to_drive.py` (for `.ipynb` + `8` Speaker Notes `.docx`), `sync_all_drive_deliverables.py` (for remaining `.docx` / LMS / `00_START_HERE_Program_Roadmap` Google Doc via `build_start_here_batch.py`).
3. **Visual Check & Mandatory Audits (`0` errors required):**
   - Render modified slides/Word pages (`pdftoppm` / `libreoffice --headless --convert-to pdf`) and inspect PNGs visually for layout/overflow.
   - Run `/home/antigravity/.venv/bin/python /home/antigravity/work/final_end_to_end_audit.py` and `/home/antigravity/.venv/bin/python /home/antigravity/work/validate_repo_links.py`.
4. **Toolkit & Dual Cloud Sync (`GitHub` + `Google Drive`):**
   - Copy updated scripts/charts/docs into `_Build_Toolkit_And_Agent_Handoff/`, update Google Drive folder `1OpE7e7G8Tg_4wz9JtxHjbOxsxCz-ttGG` cleanly via `upload_handoff_to_drive.py`, and run `git add -A && git commit && git push origin main` on GitHub (`nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program`).

### 4. Current User Task To Execute Now
<INSERT YOUR SPECIFIC NEW REQUEST OR NEXT FEATURE HERE>
```

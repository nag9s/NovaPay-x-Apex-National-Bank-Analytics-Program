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
- **Speaker Notes Standard (Zero-Commentary + Inline Quick References Across ALL `350` Slides + ALL `150` Notebook Scripts):**
  - Applies identically to **every slide (`50/50` per deck, covering both `1–35` Core AND `36–50` Buffer)** and **every code cell (`150/150` across all `28` notebooks)**.
  - Write **strictly `4` paragraphs** (`\n\n`-separated) of crisp, natural **Solution Architect / Principal Data Scientist first-person read-aloud prose** (`"We calculate..."`, `"On Apex National Bank's portfolio..."`).
  - Target `180–280` words (`>= 1,180` characters per slide; `188–401` words / `1,480–3,340` chars per notebook spoken script). Dense Python-expression slides (such as `Mod 2 S47`) must never dip below `150` words and `>= 1,180` chars.
  - **NEVER** include third-person running commentary (`ROOM CHECK & BUG RESCUE`, `Visual & Diagram Reading Guide`, `Console Output Interpretation` prose), stage directions, or instructor imperatives (`Read`, `Study`, `Compare`, `Start`, `Walk`, `Look`, `Watch`, `Scan`, `Notice`, `Verify`, `Check`, `Inspect`, `Observe`, `Examine`, `Review`, `Stepping`, `Visualizing`, `Trace`, `Remember`, `Keep`, `Consider`, `Ask`, `Tell`, `Point out`, `Remind`, `Have learners`, `Be careful`, `Do not`, `Don't`, `Think carefully`, `Compute`, `SAY:`, `SHOW:`, `ASK:` -> `0` hits required on `clean_speaker_notes_lib.UNIFIED_CUE`).
  - **Google Slides Inline Standard (`interweave_inline_slide_notes.py`):** Use **zero Markdown backticks (`)** and **zero `**` bold markers** inside `mod1_notes.py`–`mod7_notes.py` speaker notes, and maintain the compact `--- QUICK REFERENCE (AT-A-GLANCE) ---` block cleanly below Paragraph 4 inside Presenter View (`0` separate `*_Slides_Speaker_Notes.docx` Word files needed).
  - **Notebooks (`speaker_notes_lib/`):** Preserve structured 3-column Statement tables cleanly below the 4-paragraph spoken script with executed outputs folded into the final `Executed Output Summary` / `Expected Sanity Target` row, and keep `CrestPay` Practice coaching notes spoiler-free.
- **Cross-Slide "Why This vs. Rejected Alternatives" Narrative:**
  - Never limit algorithm or metric justifications to a single overview slide (like Slide 2). Across **all relevant slides and 4-paragraph speaker notes**, explain both **why** the chosen model/metric fits the P&L or regulatory mandate AND **why competing metrics/methods fail or mislead** (e.g., `RMSE` + `WAPE` vs. `MAE`/`R²`-only/`MAPE`; `ROC-AUC` + cost cutoff vs. `Accuracy`; `Silhouette + Knee + ARI + PSI` vs. raw `Inertia`/`argmax(Silhouette)` at `K=2`).
- **Interactive Communication Preference:**
  - When responding to the user in collaborative sessions, **first provide a clean rephrased version of their message** (to support their written communication polish), then brainstorm or present results concisely.
- **Keep Existing IDs & Counts Intact:**
  - Preserve `50` slides per presentation (`Mod1_50Slides`..`Mod7_50Slides`) and exact cell counts/indices across all `28` notebooks.
  - Always update Drive files in place (`sync_notes_to_drive.py`, `sync_all_drive_deliverables.py`, `upload_handoff_to_drive.py`) and Google Slides in place (`gslides mutate raw-batch`) using the canonical IDs in `AGENT_HANDOFF_CONTEXT.md`.

### 3. Mandatory Verification, Dual-Sync & Context Upload (Every Session / Conversation)
Whenever ANY file, metric, slide, chart, or script changes—AND **at the close of every conversation**—you MUST complete ALL of the following before finishing:
1. **Slides (`Mod1`–`Mod7`):** Update live Google Slides (`update_gslides_final.py` / `polish_slide_notes_zero_commentary.py` / `interweave_inline_slide_notes.py --push`) → refresh `gslides_cache/Mod1..7.json` → re-export `.pptx` & `.pdf` decks (`export_all_7_decks.py`).
2. **Notebooks & Word Manuals:** Run `build_notebook_speaker_notes.py` + `sync_notes_to_drive.py` (for `.ipynb` + `8` Notebook Speaker Notes `.docx`), `sync_all_drive_deliverables.py` (for remaining `.docx` / LMS / `00_START_HERE_Program_Roadmap` Google Doc via `build_start_here_batch.py`).
3. **Upload Updated Conversation Context (`AGENT_HANDOFF_CONTEXT.md` + `NEXT_AGENT_PROMPT.md`):** Update `_Build_Toolkit_And_Agent_Handoff/AGENT_HANDOFF_CONTEXT.md` and `NEXT_AGENT_PROMPT.md` with the latest architectural decisions, verified sync state, user preferences, and open/next steps, and copy them into `/home/antigravity/work/`.
4. **Visual Check & Mandatory Audits (`0` errors required):**
   - Render modified slides/Word pages (`pdftoppm` / `libreoffice --headless --convert-to pdf`) and inspect PNGs visually for layout/overflow.
   - Run `/home/antigravity/.venv/bin/python /home/antigravity/work/final_end_to_end_audit.py` and `/home/antigravity/.venv/bin/python /home/antigravity/work/validate_repo_links.py`.
5. **Dual Cloud Push (`Google Drive` + `GitHub`):**
   - Update Google Drive folder `1OpE7e7G8Tg_4wz9JtxHjbOxsxCz-ttGG` in place via `/home/antigravity/.venv/bin/python -u /home/antigravity/work/upload_handoff_to_drive.py` (syncs `README.md`, `AGENT_HANDOFF_CONTEXT.md`, `NEXT_AGENT_PROMPT.md`, and `_Build_Toolkit_And_Agent_Handoff.zip`).
   - Run `git add -A && git commit && git push origin main` on GitHub (`nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program`).

### 4. Current User Task / Snapshot To Pick Up From
Read Section 5 of `_Build_Toolkit_And_Agent_Handoff/AGENT_HANDOFF_CONTEXT.md` first: all `505` speaker notes (`350` slides + `155` `1-to-1` notebook drawers) follow the **Zero-Commentary Read-Aloud** standard (`0` `UNIFIED_CUE` hits). Specifically, `00_PreRead_Mod2` now runs as an `11`-step Pandas Getting Started progression (zero CSV files) with quick wins at every block; all `21` executable notebooks include mid-flow Stage Quick-Win checkpoints (`CrestPay Practice` `# TODO` skeletons untouched); every code cell (`155 / 155`) aligns **1-to-1** directly beneath its `<details>` drawer (`Step X (Cell Y)` headers matching slides) with expanded parameter/argument tables, restored `Graph / Visual Interpretation` rows across all `31` visual cells, and un-truncated code boxes in all `8` `.docx` guides; and all `28` notebooks, `8` Notebook `.docx` guides, `7` `.pptx`/`.pdf` decks, and Coursebook/Textbooks/Binder/Roadmap manuals are synced across Google Drive and GitHub with `0` audit errors. Begin any new enhancement directly from this reconciled baseline.
<INSERT USER'S LATEST REQUEST HERE>
```



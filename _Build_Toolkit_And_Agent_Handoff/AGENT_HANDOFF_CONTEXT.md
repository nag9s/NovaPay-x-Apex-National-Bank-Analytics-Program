# Agent Handoff Context: NovaPay × Apex National Bank (16-Hour Applied Analytics Program)

> **Purpose:** Complete technical context, IDs, canonical `seed=42` numbers, generator/sync architecture, and guardrails so any incoming engineer or AI agent can maintain, extend, rebuild, audit, and synchronize all program artifacts across **GitHub** and **Google Drive / Google Slides / Google Docs** with zero loss of fidelity.

---

## 1. Repository & Google Drive Ecosystem Map

- **GitHub Repository:** `https://github.com/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program`
- **Local Repo Clone (VM):** `/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program`
- **Generator Workspace Expected by Scripts:** `/home/antigravity/work` (bootstrap by copying everything from `_Build_Toolkit_And_Agent_Handoff/` into `/home/antigravity/work/` before running scripts directly).
- **Google Drive Root Folder ID:** `1KfJunVVWa-6wJPAa3RjnKdTtuyodM2sM` ([Open Drive Root](https://drive.google.com/drive/folders/1KfJunVVWa-6wJPAa3RjnKdTtuyodM2sM))
- **Synced Roadmap Google Doc ID:** `1sNOS0H45TGHXhwbZElRAujF1CdiamE_hNla1vgkTqj0` ([Open Roadmap Doc](https://docs.google.com/document/d/1sNOS0H45TGHXhwbZElRAujF1CdiamE_hNla1vgkTqj0/edit))

### Drive Subfolder IDs (`drive_folder_ids.json`)

| Repo Folder | Google Drive Folder ID | Purpose |
| :--- | :--- | :--- |
| `00_Masters_And_Onboarding` | `1ncwsicwNzsVDHMghc6oBSsYfTl_mnqig` | Onboarding Kit, Unified Master Coursebook (`Ch0–Ch7`), Master Instructor Binder |
| `01_Mod1_Foundations_And_Economics` | `1kXMWy4msNTA2QARodHDasziaOlzefURb` | Module 1 Pre-Read + Main NB01, `Mod1_50Slides`, Playbook, Ch0–1 Textbook, NB Notes `.docx` |
| `02_Mod2_Python_NumPy_Pandas_Viz` | `1_N4-QDfXCovVeXgHBPeivN0GqvQEtl5K` | Module 2 Pre-Read + Main NB02, `Mod2_50Slides`, Playbook, Ch2 Textbook, NB Notes `.docx` |
| `03_Mod3_Descriptive_Stats_Portfolio` | `1mIxYY6FmygCXZEdIyn9V9WxFwqjRMJRU` | Module 3 Pre-Read + Main NB03, `Mod3_50Slides`, Playbook, Ch3 `_v2` Textbook, NB Notes `.docx` |
| `04_Mod4_Diagnostic_EDA_FeatureEng` | `1tPSGFmcNeliHEbu7mHE_jiy3m_f-HgIq` | Module 4 Pre-Read + Main NB04, `Mod4_50Slides`, Playbook, NB Notes `.docx` |
| `05_Mod5_Spend_Forecasting_Regression` | `1xDww-31AgYotq09JuuFmeke5wl-DxCyN` | Module 5 Pre-Read + Main NB05, `Mod5_50Slides`, Playbook, NB Notes `.docx` |
| `06_Mod6_Default_Risk_Classification` | `1oZWyVvyJhdDJrnNMdIYFeXgIxpn0agur` | Module 6 Pre-Read + Main NB06, `Mod6_50Slides`, Playbook, NB Notes `.docx` |
| `07_Mod7_Cardholder_Segmentation` | `17tdcimCW8Rj4rIZl1vyZzXXqqxQtJ5TS` | Module 7 Pre-Read + Main NB07, `Mod7_50Slides`, Playbook, NB Notes `.docx` |
| `08_Certification_And_Capstone` | `1oZPYKr4pu4NNpzDykPVR84rq9oUcnLb2` | `29Q_Certification_Bank.docx`, `_LMS.xlsx`, `_LMS.csv`, `Mod7_Capstone_Brief_Rubric.docx` |
| `09_Practice_And_Solutions_CrestPay` | `1vd3INMYPIBbbtwqHNgQV-sobQbluSjqV` | Standalone B2B CrestPay × Horizon (`09_Practice_And_Solutions_CrestPay/Practice_Notebooks/` + `09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/` + `CrestPay_Notebooks_Speaker_Notes.docx`) |
| `_Build_Toolkit_And_Agent_Handoff` | `1OpE7e7G8Tg_4wz9JtxHjbOxsxCz-ttGG` | Full Python source generator project, charts, audit & sync suites (`README.md` `1aE7F8Q4gZCX-ilr8O6DB7fh9LYNz3rUq`, `AGENT_HANDOFF_CONTEXT.md` `19hsI7vL7Qb0dKdOFbmVnM3V6CUdoq_9k`, `NEXT_AGENT_PROMPT.md` `11223GXP08h2e-ztS-8OsDBN4jiSpkCSF`, `_Build_Toolkit_And_Agent_Handoff.zip` `1-dS_lD8GRbcHaO0hUiejNPlQRtjWpoR-`) |

### Google Slides Presentation IDs (`7 × 50` Slides)

| Deck | Presentation ID | Google Slides URL |
| :--- | :--- | :--- |
| `Mod1_50Slides` | `11nPswPQJpDoPvlLuCZzhBxqhbg_dq1zuqtAtuAP4FX8` | https://docs.google.com/presentation/d/11nPswPQJpDoPvlLuCZzhBxqhbg_dq1zuqtAtuAP4FX8/edit |
| `Mod2_50Slides` | `1gO-N-ftTBHcfI7yFBMKwSACRN7sO0gY0pDy5erpTCYM` | https://docs.google.com/presentation/d/1gO-N-ftTBHcfI7yFBMKwSACRN7sO0gY0pDy5erpTCYM/edit |
| `Mod3_50Slides` | `1orxtkSrbHFQk6aSAOuxmnlI0fj-NOo8aqbOXfsGix18` | https://docs.google.com/presentation/d/1orxtkSrbHFQk6aSAOuxmnlI0fj-NOo8aqbOXfsGix18/edit |
| `Mod4_50Slides` | `1Dss6yEFDLU2Ebia-y2kLw4VfFZL5ULVq8haTXvfi000` | https://docs.google.com/presentation/d/1Dss6yEFDLU2Ebia-y2kLw4VfFZL5ULVq8haTXvfi000/edit |
| `Mod5_50Slides` | `1V0qBob3cAWbkQqyExygbCziS--sHyd_0JEYH9r9PQB0` | https://docs.google.com/presentation/d/1V0qBob3cAWbkQqyExygbCziS--sHyd_0JEYH9r9PQB0/edit |
| `Mod6_50Slides` | `10bn3vc5Tj70BkpddNCLeJUUhn61JLRBWHqMHQAvFyKE` | https://docs.google.com/presentation/d/10bn3vc5Tj70BkpddNCLeJUUhn61JLRBWHqMHQAvFyKE/edit |
| `Mod7_50Slides` | `1NCPQwZWeslgEc9XhUjXBWNHP9p9K65_HcadhPk66be0` | https://docs.google.com/presentation/d/1NCPQwZWeslgEc9XhUjXBWNHP9p9K65_HcadhPk66be0/edit |

### Word Notebook Speaker Notes Companions (`drive_speaker_notes_ids.json`)
- **Notebook Manuals (un-truncated code panels, embedded plot PNGs & structured `Step X (Cell Y)` parameter/output/`Graph / Visual Interpretation` tables across `155` `1-to-1` cells):**
  - `Mod1_Notebook_Speaker_Notes.docx`: `1rTBWozjjmNN4JzyqRfjwbmk3BSjsOpUq`
  - `Mod2_Notebook_Speaker_Notes.docx`: `1jCFDoNBsFnLHuLuOCs9DnSivSQsjNmdG`
  - `Mod3_Notebook_Speaker_Notes.docx`: `1Ztjw-wPvhGslHT9IGyF_JYwQXYJ96Wzj`
  - `Mod4_Notebook_Speaker_Notes.docx`: `1_npiBHPzBnCFbpZDFGpgGLFO-cE4z9_3`
  - `Mod5_Notebook_Speaker_Notes.docx`: `112qUdvoy-26mXnLBX27sDpIav1iAyB-5`
  - `Mod6_Notebook_Speaker_Notes.docx`: `1_h1U5h438fVDSuTjoaG-dfzPI4JeWBqI`
  - `Mod7_Notebook_Speaker_Notes.docx`: `1fCY8wniYuquZtQX-oEv42NaHORhF0Z_L`
  - `CrestPay_Notebooks_Speaker_Notes.docx`: `1MHZ2-G48HUta6kVH8YWyN2qW8uOnBmr6`

*(All `350` slide quick-reference anchors now live directly **inline** inside Google Slides Presenter View via `interweave_inline_slide_notes.py`; exact File IDs for all 28 `.ipynb` files are stored in `sync_notes_to_drive.py`, and all 17 `.docx`/`.xlsx`/`.csv` IDs are in `sync_all_drive_deliverables.py`.)*

---

## 2. Canonical `seed=42` Single Source of Truth (Zero Drift Allowed)

Every slide, chart, table, Word manual, notebook, and speaker note MUST strictly match the executed outputs of `load_novapay_apex_data(seed=42)` (Primary Track) and `load_crestpay_horizon_data(seed=42)` (Practice Track):

- **Primary Track (`NovaPay × Apex National Bank`):**
  - `cardholders_df`: `1,000 × 16` | `bureau_snapshot_df`: `1,000 × 6` (**exact `9 NaNs` = `0.9%`**) | `transactions_df`: `6,000 × 7` (**`4` dormant cards dropped by inner join: `1,000 → 996`**) | `monthly_portfolio_df`: `24 × 5` (`+34.63%` 24-month spend growth `$3.16M → $4.25M`; `+18.48%` YoY).
  - **Mod 1:** Trailing Qtr Spend `\$3,850,911.53` (`\$3,850.91` avg) | Interchange `1.85%` (`\$71,241.86` pool) | Avg Util `35.48%` | Default `30.80%` (`692` Good / `308` Bad) | Asymmetry `\$5,000` FP vs. `\$150` FN (`33.3×`; `\$270,270` spend break-even). Tiers: Classic (`278`, `\$1,563.82`, `40.31%` util, `40.29%` def), Platinum (`332`, `\$2,893.51`, `44.77%` util, `41.57%` def — Risk Hotspot; Classic+Platinum = `250/308 = 81.2%` of defaults), Signature (`230`, `\$4,735.38`, `27.41%` util, `20.43%` def), Infinite (`160`, `\$8,539.91`, `\$1.37M` = `35.5%` spend, `19.41%` util, `6.87%` def). Transactions: Contactless `47.33%`, E-Com Token `30.85%`, Chip EMV `21.82%`, Cross-Border `14.22%` (`853 / 6,000`).
  - **Mod 3:** Mean `\$3,850.91` vs. Median `\$2,963.57` (skew `+2.515`), `Util%` vs `GoodBad` `r = -0.559`, `PrevSpend` vs `NextSpend` `r = +0.97` (core), `PrevSpend` vs `AvgMoSpend` `r = +0.999`.
  - **Mod 4:** Median imputation preserves exact `26.83%` median (`~33.3%` NaN default vs `~31%` non-NaN MCAR check); Global IQR (`\$7,763`) clips `73.8%` of Infinite VIPs vs Tier-Aware P99 (`\$13,899`); `CreditHistory A34` `81.0%` Good vs `A30` `44.1%` (`A32` = `521` accts, `χ² = 38.53`, Cramér's `V = 0.196`); `17` encoded features.
  - **Mod 5 (CFO Spend, `n=200` holdout):** Simple OLS `R² = 0.7643`, `RMSE = \$1,578`, `MAPE = 24.18%`, `Max Error = \$13,901`. Clean Multiple OLS (`p=6`): `R² = 0.9380`, `Adj R² = 0.9361`, `RMSE = \$809`, `MAE = \$532`, `MAPE = 16.92%`, `Max Error = \$6,566`. Collinear OLS (`VIF = 15.19` on `avg_monthly_spend`): `R² = 0.9809`, `RMSE = \$450`. RidgeCV (`α = 0.01`): `R² = 0.9809`. Champion **LassoCV (`L1, α = 11.94`, scaled)**: **`R² = 0.9811`**, `Adj R² = 0.9802`, `RMSE = \$447`, `MAE = \$358`, `MAPE = 10.76%`, `WAPE = 7.31%`, `Max Error = \$1,195` (`0.07%` interchange forecast error; `+33.0%` QoQ spend climb `\$3,850.91 → \$5,121.74`).
  - **Mod 6 (CRO Default Risk, `n=250` holdout):** **Logistic Regression**: Top **`ROC-AUC = 0.8478`**, `PR-AUC = 0.9123`, `Brier = 0.1367`, `82.0%` Acc; shifting threshold `0.50 → 0.80` lifts Bad Recall `66.2% → 85.7%` (`66/77`), cuts FP `26 → 11` (`19 → 50` FN), and slashes expected loss **`53.0%`** (`\$132,850 → \$62,500`, saving `\$70,350`). Unpruned DT (`d=15`, `129` leaves): `100.0% Train → 68.8% Test` (`31.2`-pt drop, `AUC = 0.6593`). Tuned DT (`d=4`, `12` leaves): `76.0% Test`, `AUC = 0.7859`. Random Forest (`200` trees, `d=6`): `84.4% Train → 82.0% Test` (`2.4`-pt gap, `AUC = 0.8180`, `27` FP). Recalibration: `69.2/30.8 → 95/5` (`Δ = +2.1350`) / `96.8/3.2` (`Δ = +2.6000`).
  - **Mod 7 (CMO Unsupervised Personas, `K=4`, zero labels):** `X_scaled` (`5` features, unscaled `ARI = 0.5404`): Inertia drops `-65.0%` (`1,718.4 → 602.1`), `Silhouette = 0.5672` (`K=2 = 0.6398`), `Calinski-Harabasz = 2,424.8`, `PCA 2D = 92.08%`, `ARI = 0.9946` (`Ward ARI = 0.9854`, `KM–Ward = 0.9909`). Personas: Affluent (`n=218`, `\$8,532`, `49.6%` clean spend pool / `\$1.86M`, `7.34%` def), Everyday (`n=329`, `\$3,473`, `\$1.14M`, `23.40%` def), High-Utilization Revolvers (`n=258`, `78.0%` util, `\$2,592`, `74.42%` def), Dormant (`n=195`, `\$387`, `11.79%` def). MLOps: NB07 PSI creep `0.0072 → 1.7190` + `10%` randomized holdout control.
- **Secondary Practice Track (`CrestPay × Horizon Commerce` in Folder `09`):**
  - `1,000` SMB merchants, `2.10%` take rate, `\$8,000` FP vs. `\$240` FN (`33.3×` asymmetry), `LassoCV`, `Random Forest` (`0.882` ROC-AUC), `K=4` personas (`Silhouette = 0.7635`, `ARI = 1.000`).

---

## 3. Build Project Script Inventory (`_Build_Toolkit_And_Agent_Handoff/`)

Copy everything cleanly to `/home/antigravity/work/` before running scripts in a new environment:

```bash
mkdir -p /home/antigravity/work
cp -r /home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program/_Build_Toolkit_And_Agent_Handoff/* /home/antigravity/work/
```

### Core Pipeline Scripts
1. **Notebook Speaker Notes (`150` Collapsed HTML `<details>` Drawers + `8` Word Companion Manuals):**
   - `build_notebook_speaker_notes.py` + `clean_speaker_notes_lib.py` + `speaker_notes_lib/` (`__init__.py`, `notes_mod1_2.py`, `notes_mod3_4.py`, `notes_mod5_7.py`, `notes_crestpay.py`, `notes_crestpay_practice.py`, `notes_crestpay_solutions.py`).
   - Run `/home/antigravity/.venv/bin/python /home/antigravity/work/build_notebook_speaker_notes.py` to idempotently update all `28` `.ipynb` files (via `<!-- INSTRUCTOR_NOTES_START -->`..`<!-- INSTRUCTOR_NOTES_END -->`, `0` cell index shifts) and rebuild all `8` `.docx` manuals under the Zero-Commentary + Reference Tables standard (`Executed Output Summary` folded into the 3-column table).
   - Sync to Drive via `/home/antigravity/.venv/bin/python -u /home/antigravity/work/sync_notes_to_drive.py` (includes `3.6s` spacing + automatic backoff for Drive rate limits).
2. **Google Slides (`Mod1_50Slides`–`Mod7_50Slides` & `.pptx` / `.pdf` Exports):**
   - Speaker note dictionaries (`50` × 4-paragraph zero-commentary read-aloud scripts + inline `--- QUICK REFERENCE (AT-A-GLANCE) ---` anchors): `mod1_notes.py` through `mod7_notes.py`, cross-slide patchers `cross_slide_*.py`, zero-commentary verifier `polish_slide_notes_zero_commentary.py`, and inline anchor weaver `interweave_inline_slide_notes.py`.
   - Rebuild/push inline speaker notes to live Google Slides via `/home/antigravity/.venv/bin/python -u /home/antigravity/work/interweave_inline_slide_notes.py --push` (and `--dry-run` to preview/validate).
   - Slide deck generators & theme: `pptx_theme.py`, `mod1_slides_core.py`..`mod7_slides_core.py`, `mod1_slides_buffer.py`..`mod7_slides_buffer.py`.
   - Live Google Slides updater & exporter: `update_gslides_final.py` (validates `350` scripts, pushes speaker notes + body edits via `gslides mutate raw-batch`, updates `gslides_cache/Mod1..7.json`), `apply_cross_slide_upgrades.py` + `cross_slide_mod1.py` / `cross_slide_mod2_4.py` / `cross_slide_mod5_7.py` (idempotent cross-slide body/table/notes comparative rationale applicator + preflight), `export_all_7_decks.py` (exports all `7` `.pptx` + `7` `.pdf` decks back into the repo), `update_slides_images.py` (chart image replacements), `verify_gslides_deck.py`.
3. **High-DPI Charts (`charts_mod1..7/`, `charts_master_fixed/`, `charts_p12/`, `preread*.png`):**
   - `generate_master_charts.py`, `generate_mod1_charts.py`..`generate_mod7_charts.py`.
4. **Word Manuals, Certification Bank & Sync:**
   - `docx_theme.py`, `build_deep_coursebook_and_phase3.py`, `align_docs_alternatives.py` (idempotent comparative Method & Metric Selection Contracts for `Phase1`, `Phase2`, and `Master_Instructor_Binder`), `reconcile_remaining_docx.py`, `upgrade_coursebook.py`, `upgrade_instructor_kit.py`, `upgrade_phase_docs_and_ops.py`, `reconcile_exams_and_roadmap.py`, `build_start_here_batch.py`, `sync_all_drive_deliverables.py`.
5. **Mandatory Verification Gates (Run Before Every Commit/Push):**
   - `final_end_to_end_audit.py` — Audits all `28` `.ipynb`, `23` `.docx` (`8` Notebook Speaker Notes `.docx` + `15` Playbooks/Coursebooks/Assessments), `7` `.pptx`, `7` cached `gslides_cache/Mod*.json` decks, `.csv`, `.xlsx`, `.md` (`0` errors required).
   - `validate_repo_links.py` — Checks every relative link and Colab URL across all `.md` and `.ipynb` files (`0` broken links required).

---

## 4. Non-Negotiable Quality Standards & Going-Forward Sync Protocol

1. **Uniform Zero-Commentary Speaker Notes Standard Across ALL `500` Notes (`350` Slides + `150` Notebook Scripts):**
   - Applies uniformly to **every single slide (`50 / 50` per deck across `Mod1`–`Mod7`, covering both Core `1–35` AND Buffer `36–50`)** and **every single code cell (`150 / 150` across all `28` notebooks)**.
   - **Pure First-Person Read-Aloud Prose + Zero Commentary:** Use crisp **Solution Architect / Principal Data Scientist** spoken narration (`"We calculate..."`, `"On Apex National Bank's portfolio..."`). **NEVER** include facilitator commentary blocks (`ROOM CHECK & BUG RESCUE`, `Visual & Diagram Reading Guide`, `Console Output Interpretation`), third-person stage directions, or instructor imperatives (`Read`, `Study`, `Compare`, `Start`, `Walk`, `Look`, `Watch`, `Scan`, `Notice`, `Verify`, `Check`, `Inspect`, `Observe`, `Examine`, `Review`, `Stepping`, `Visualizing`, `Trace`, `Remember`, `Keep`, `Consider`, `Ask`, `Tell`, `Point out`, `Remind`, `Have learners`, `Be careful`, `Do not`, `Don't`, `Think carefully`, `Compute`, `SAY:`, `SHOW:`, `ASK:`). All `500 / 500` scripts must yield `0` hits on `clean_speaker_notes_lib.UNIFIED_CUE`.
   - **Verified Structure, Reference Anchors & Length Benchmarks:** Strictly **`4` `\n\n`-separated spoken paragraphs** across all `500 / 500` entries:
     - **Slides (`350` live Google Slides in Presenter View + `.pptx` Exports):** `4` pure first-person read-aloud paragraphs (`>= 4` paragraphs, `>= 150` words, `>= 1,180` chars, **zero raw Markdown backticks** `` ` `` and **zero `**`** markers in Google Slides notes), interwoven directly above an inline `--- QUICK REFERENCE (AT-A-GLANCE) ---` bullet block (`interweave_inline_slide_notes.py`) so instructors have spoken narrative and concise slide/table/metric/alternative lookup in one Presenter View pane with **no separate slide `.docx` companion window**.
     - **Notebooks (`150` `<details>` drawers across `28` `.ipynb` + `8` `*Notebook_Speaker_Notes.docx`):** Pure 4-paragraph read-aloud scripts (`188–400+` words, `>= 4` paragraphs), paired directly with a clean 3-column reference table (`Code Statement / Metric` | `What It Executes / Output` | `Why Chosen & Common Pitfalls`) whose final structured row captures the **`Executed Output Summary`** (for Pre-Read/Main/Solutions) or **`Expected Sanity Target`** (for CrestPay Practice, with spoilers excluded).
2. **Case Study Continuity & Layout Discipline:** Keep each module deck at exactly **`50` slides** (`Mod*_50Slides`), preserve `CASE STUDY • ...` eyebrows and `Slide 2` `CASE STUDY ROUTE` banners, and visually inspect LibreOffice/PDF PNG renders whenever modifying tables, charts, or slide text.
3. **Protect Practice Notebooks:** Never reveal solution code or verbatim `# TODO` answers inside `09_Practice_And_Solutions_CrestPay/Practice_Notebooks/` or its Practice coaching notes (`"is_practice": True`).
4. **Never Store Credentials:** Keep API tokens and OAuth files strictly outside Git and Drive (`final_end_to_end_audit.py` + secret regex scans must return `0` hits).
5. **Mandatory Going-Forward Dual-Sync Protocol (Every Task):**
   - Preserve every Drive & Google Slides ID via in-place updates (`gdrive mutate update <FILE_ID>`, `gslides mutate raw-batch <PRES_ID>`).
   - After ANY edit to slides, notebooks, Word guides, or source scripts, **always sync all mirrors before finishing**:
     1. **Slides:** Update Google Slides (`update_gslides_final.py` / `apply_cross_slide_upgrades.py` / `polish_slide_notes_zero_commentary.py` / `interweave_inline_slide_notes.py --push`) → refresh `gslides_cache/Mod1..7.json` → re-export `.pptx` & `.pdf` (`export_all_7_decks.py`).
     2. **Notebooks & Word Docs:** Run `build_notebook_speaker_notes.py` + `sync_notes_to_drive.py` and `sync_all_drive_deliverables.py` (plus `build_start_here_batch.py` + `gdocs mutate batch` for Roadmap Doc `1sNOS0H45TGHXhwbZElRAujF1CdiamE_hNla1vgkTqj0`).
     3. **Build Toolkit:** Copy changed scripts/docs into `_Build_Toolkit_And_Agent_Handoff/` and sync Drive folder `1OpE7e7G8Tg_4wz9JtxHjbOxsxCz-ttGG` cleanly via `upload_handoff_to_drive.py`.
     4. **Audits & Git Push:** Pass `final_end_to_end_audit.py` + `validate_repo_links.py` (`0` errors) and push cleanly to `origin/main`.
6. **Mandatory Context & Prompt Upload After Every Conversation ("Snapshot Handoff Rule"):**
   - Before ending **every substantive conversation**, ALWAYS update `_Build_Toolkit_And_Agent_Handoff/AGENT_HANDOFF_CONTEXT.md` and `_Build_Toolkit_And_Agent_Handoff/NEXT_AGENT_PROMPT.md` with the latest workspace state, verified timestamps/commit IDs, design decisions, user preferences, and open/next steps.
   - Sync both files into `/home/antigravity/work/`, run `final_end_to_end_audit.py` + `validate_repo_links.py`, execute `upload_handoff_to_drive.py` (updating `AGENT_HANDOFF_CONTEXT.md`, `NEXT_AGENT_PROMPT.md`, and `_Build_Toolkit_And_Agent_Handoff.zip` in place on Google Drive folder `1OpE7e7G8Tg_4wz9JtxHjbOxsxCz-ttGG`), and commit + push to `origin/main` so any future agent can resume seamlessly across token limits or new threads.
7. **Cross-Slide "Why This Choice vs. Alternatives" Narrative Standard (`Mod1`–`Mod7`):**
   - Never restrict metric, model, or engineering rationale solely to an overview slide (such as Slide 2). Across **all relevant slides and 4-paragraph read-aloud speaker notes**, explain both **why** the selected technique/metric fits the P&L or regulatory mandate AND **why competing alternatives mislead or fail**:
     - **CFO Spend (`LassoCV`, `R² = 0.9811`, `RMSE = $447`, `WAPE = 7.31%`):** Contrast why `L1` Lasso solves collinearity (`r = +0.999`, `VIF = 15.19`) cleanly; why `R²` alone is unitless and inflates on extra columns; why `RMSE` penalizes large VIP forecast misses harder than `MAE ($358)` alone; and why `MAPE` breaks near `$0` dormant accounts (`WAPE` safeguard).
     - **CRO Risk (`Logistic Regression`, `ROC-AUC = 0.8478`, `-53.0%` loss cut):** Contrast why plain `Accuracy` fails catastrophically under `$5,000 FP vs. $150 FN` (`33.3×`) asymmetry and `~3%` real-world prime base rates (`97%` dummy accuracy, `0%` defaults caught); why `ROC-AUC` separates ranking quality from policy cutoff tuning (`0.50 → 0.80`); and why `PR-AUC (0.9123)` + `Brier (0.1367)` + `SR 11-7 / ECOA` transparency matter alongside `Random Forest (d=6)`.
     - **CMO Personas (`K-Means K=4`, `Silhouette = 0.5672`, `ARI = 0.9946`, `PSI`):** Contrast why supervised metrics (`Accuracy`, `R²`) do not apply during training; why unscaled clustering collapses (`ARI = 0.5404`); why raw minimum `Inertia (SSE)` trivially favors `K=N`; and why blindly maximizing `Silhouette` (`K=2 = 0.6398`) merges distinct behavioral tribes, whereas pairing `Silhouette (0.5672)` + `-65.0%` Elbow knee + `ARI` + `PSI` produces actionable segments.
8. **User Communication Coaching Preference (Going Forward):**
   - When responding directly to the user in collaborative turns, **first rephrase the user's message** into clean, natural written English (e.g., concise + executive polish) to help strengthen their written communication skills, and then proceed to brainstorming or execution.

---

## 5. Current Completed Snapshot (As of `2027-01-02`)

- **Inline Slide Quick Reference Interweaving & Redundant `.docx` Cleanup — COMPLETE & SYNCED:**
  - Pulled `origin/main` (`726a5d4`), synced `/home/antigravity/work/`, and built `interweave_inline_slide_notes.py` to interweave concise, non-redundant `--- QUICK REFERENCE (AT-A-GLANCE) ---` lookup bullets directly beneath the `4` spoken paragraphs across all **`350 / 350` live Google Slides (`Mod1_50Slides`–`Mod7_50Slides`)**—keeping top-to-bottom Presenter View delivery effortless with zero stage cues or markdown syntax.
  - Refreshed `gslides_cache/Mod1..7.json`, re-exported all `7` `.pptx` decks into the repository, and **removed all `7` redundant `Mod1_Slides_Speaker_Notes.docx`–`Mod7_Slides_Speaker_Notes.docx` files** (trashed on Google Drive and deleted via `git rm` along with `build_slide_speaker_notes_docx.py`, `sync_slide_notes_docx_to_drive.py`, and `drive_slide_speaker_notes_ids.json`), leaving `23` active `.docx` manuals (`8` Notebook Speaker Notes + `15` Playbooks/Coursebooks/Assessments).
- **Previously Completed Zero-Commentary Notes, Notebook Tables & Cross-Slide Rationale (`Mod1`–`Mod7`) — LIVE:**
  - Stripped all facilitator commentary blocks and imperative cues across all `150` scripts in `speaker_notes_lib/` (`clean_speaker_notes_lib.py` -> `min_words=188`, `avg=268.7`, `0` `UNIFIED_CUE` hits) and `350` slide notes (`polish_slide_notes_zero_commentary.py` -> `0/350` hits); rebuilt all `28` `.ipynb` collapsed `<details>` drawers and `8` `*Notebook_Speaker_Notes.docx` guides (`build_notebook_speaker_notes.py`).
  - `334 / 350` slides (`Mod1`–`Mod7`) weave chosen-vs-rejected rationales across Slide 2 cards, callouts, matrices, and speaker notes, aligned across Coursebook §7.3, Ch. 1–3 Textbooks (§1.7, §2.10, §3.6), and Instructor Binder §3.
- **Verification & Sync:** Updated `README.md`, `00_START_HERE_Program_Roadmap.md`, `final_end_to_end_audit.py`, `AGENT_HANDOFF_CONTEXT.md`, and `NEXT_AGENT_PROMPT.md`; verified `0` errors across `final_end_to_end_audit.py`, `validate_repo_links.py`, and inline `.pptx` presenter notes checks, then synced `_Build_Toolkit_And_Agent_Handoff` to Google Drive and pushed to `origin/main`.



### Latest Session Snapshot (2027-01-02 — Mod 2 Pre-Read 11-Step Progression, 1-to-1 Cell Alignment & Parameter/Graph Notes)
- **Mod 2 Pre-Read Expansion (`expand_mod2_preread.py`):** Expanded [`00_PreRead_Mod2_NumPy_Pandas_Visualization_Constructs.ipynb`](./../02_Mod2_Python_NumPy_Pandas_Viz/00_PreRead_Mod2_NumPy_Pandas_Visualization_Constructs.ipynb) from `6` dense cells into **`11` paced steps** modeled on the official Pandas Getting Started tutorials using purely in-memory `NovaPay × Apex` + `Scores` datasets (`0` CSV files) and instant top-3 / shape quick wins at every step, culminating in Step 11 (`C22`) `preread2_viz_grammar.png` (`2×2` Pandas `.plot()` + Seaborn).
- **1-to-1 Cell Alignment & Stage Quick-Win Checkpoints (`align_cells_and_checkpoints.py`):** Inserted `13` dedicated Markdown anchors (`01_Intro`, `02_Python`, `03_Descriptive`, `05_Spend`, `06_Default`) so all **`155 / 155` code cells across `28` notebooks** align strictly `1-to-1` (`target_md_idx == code_idx - 1`) with `Step X (Cell Y)` headers matching existing slide references; added Stage Quick-Win checkpoints across executable Setup/split cells (`CrestPay Practice` `# TODO` blocks untouched); re-executed all `21` runnable notebooks cleanly (`exit 0`, `31` plot PNGs verified).
- **Parameter, Output & Visual Interpretation Upgrades (`upgrade_speaker_notes_lib.py`, `build_notebook_speaker_notes.py`):** Restored **`Graph / Visual Interpretation`** (`diagram_interp`) rows across all `31` chart cells in both `<details>` drawers and `.docx` manuals; upgraded column headers to `Code Statement & Key Parameters | What It Executes / Arguments Explained | Output / Graph Interpretation & Watchouts`; enriched all `41` previously 1-row entries across `Mod1–7` & `CrestPay 01–07` to `2–4` detailed parameter/output rows (`0` cues on `clean_speaker_notes_lib.py`); removed the `2,600`-char code truncation limit across all `8` `*Notebook_Speaker_Notes.docx` guides.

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

### Word Notebook Companion Manuals (`drive_speaker_notes_ids.json`)
- `Mod1_Notebook_Speaker_Notes.docx`: `1rTBWozjjmNN4JzyqRfjwbmk3BSjsOpUq`
- `Mod2_Notebook_Speaker_Notes.docx`: `1jCFDoNBsFnLHuLuOCs9DnSivSQsjNmdG`
- `Mod3_Notebook_Speaker_Notes.docx`: `1Ztjw-wPvhGslHT9IGyF_JYwQXYJ96Wzj`
- `Mod4_Notebook_Speaker_Notes.docx`: `1_npiBHPzBnCFbpZDFGpgGLFO-cE4z9_3`
- `Mod5_Notebook_Speaker_Notes.docx`: `112qUdvoy-26mXnLBX27sDpIav1iAyB-5`
- `Mod6_Notebook_Speaker_Notes.docx`: `1_h1U5h438fVDSuTjoaG-dfzPI4JeWBqI`
- `Mod7_Notebook_Speaker_Notes.docx`: `1fCY8wniYuquZtQX-oEv42NaHORhF0Z_L`
- `CrestPay_Notebooks_Speaker_Notes.docx`: `1MHZ2-G48HUta6kVH8YWyN2qW8uOnBmr6`

*(Exact File IDs for all 28 `.ipynb` files are stored in `sync_notes_to_drive.py`, and all 17 `.docx`/`.xlsx`/`.csv` IDs are in `sync_all_drive_deliverables.py`.)*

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
   - `build_notebook_speaker_notes.py` + `speaker_notes_lib/` (`__init__.py`, `notes_mod1_2.py`, `notes_mod3_4.py`, `notes_mod5_7.py`, `notes_crestpay.py`, `notes_crestpay_practice.py`, `notes_crestpay_solutions.py`).
   - Run `/home/antigravity/.venv/bin/python /home/antigravity/work/build_notebook_speaker_notes.py` to idempotently update all `28` `.ipynb` files (via `<!-- INSTRUCTOR_NOTES_START -->`..`<!-- INSTRUCTOR_NOTES_END -->`, `0` cell index shifts) and rebuild all `8` `.docx` manuals.
   - Sync to Drive via `/home/antigravity/.venv/bin/python -u /home/antigravity/work/sync_notes_to_drive.py` (includes `3.6s` spacing + automatic backoff for Drive rate limits).
2. **Google Slides (`Mod1_50Slides`–`Mod7_50Slides` + `.pptx` / `.pdf` Exports):**
   - Speaker note dictionaries (`50` × 4-paragraph verbatim read-aloud scripts each): `mod1_notes.py` through `mod7_notes.py`.
   - Slide deck generators & theme: `pptx_theme.py`, `mod1_slides_core.py`..`mod7_slides_core.py`, `mod1_slides_buffer.py`..`mod7_slides_buffer.py`.
   - Live Google Slides updater & exporter: `update_gslides_final.py` (validates `350` scripts, pushes speaker notes + body edits via `gslides mutate raw-batch`, updates `gslides_cache/Mod1..7.json`), `apply_cross_slide_upgrades.py` + `cross_slide_mod1.py` / `cross_slide_mod2_4.py` / `cross_slide_mod5_7.py` (idempotent cross-slide body/table/notes comparative rationale applicator + preflight), `export_all_7_decks.py` (exports all `7` `.pptx` + `7` `.pdf` decks back into the repo), `update_slides_images.py` (chart image replacements), `verify_gslides_deck.py`.
3. **High-DPI Charts (`charts_mod1..7/`, `charts_master_fixed/`, `charts_p12/`, `preread*.png`):**
   - `generate_master_charts.py`, `generate_mod1_charts.py`..`generate_mod7_charts.py`.
4. **Word Manuals, Certification Bank & Sync:**
   - `docx_theme.py`, `build_deep_coursebook_and_phase3.py`, `align_docs_alternatives.py` (idempotent comparative Method & Metric Selection Contracts for `Phase1`, `Phase2`, and `Master_Instructor_Binder`), `reconcile_remaining_docx.py`, `upgrade_coursebook.py`, `upgrade_instructor_kit.py`, `upgrade_phase_docs_and_ops.py`, `reconcile_exams_and_roadmap.py`, `build_start_here_batch.py`, `sync_all_drive_deliverables.py`.
5. **Mandatory Verification Gates (Run Before Every Commit/Push):**
   - `final_end_to_end_audit.py` — Audits all `28` `.ipynb`, `23` `.docx`, `7` `.pptx`, `7` cached `gslides_cache/Mod*.json` decks, `.csv`, `.xlsx`, `.md` (`0` errors required).
   - `validate_repo_links.py` — Checks every relative link and Colab URL across all `.md` and `.ipynb` files (`0` broken links required).

---

## 4. Non-Negotiable Quality Standards & Going-Forward Sync Protocol

1. **Uniform Speaker Notes Standard Across ALL `500` Notes (`350` Slides + `150` Notebook Scripts):**
   - Applies uniformly to **every single slide (`50 / 50` per deck across `Mod1`–`Mod7`, covering both Core `1–35` AND Buffer `36–50`)** and **every single code cell (`150 / 150` across all `28` notebooks)**.
   - **Voice & Style:** Crisp **Solution Architect / Principal Data Scientist** first-person verbatim read-aloud prose (`"We calculate..."`, `"On Apex National Bank's portfolio..."`). Never write third-person running commentary, stage directions, or instructor imperatives (`"Point out..."`, `"Verify..."`, `"Notice..."`, `"Check..."`, `"Inspect..."`, `"Scan down..."`, `"Ask the room..."`, `"SAY:/SHOW:/ASK:"`).
   - **Verified Structure & Length Benchmarks:** Strictly **`4` `\n\n`-separated paragraphs** across all `500 / 500` entries:
     - **Slides (`350` total):** `152–292` words (avg **`202+` words**), `>= 1,180` chars per slide (`Mod1`–`Mod7` updated notes `>= 1,230` chars). Enforce hard validation floor of `>= 4` paragraphs, `>= 150` words, and `>= 1,180` chars. Use **zero raw Markdown backticks** (`` ` ``) and **zero `**`** markers in Google Slides notes.
     - **Notebooks (`150` total across `28` `.ipynb` + `8` Word manuals):** `189–401` words (avg **`269.0` words**), `1,480–3,340` chars per spoken script, paired with intact quick-reference Statement tables, Output/Visual guides, and Room Checks.
2. **Case Study Continuity & Layout Discipline:** Keep each module deck at exactly **`50` slides** (`Mod*_50Slides`), preserve `CASE STUDY • ...` eyebrows and `Slide 2` `CASE STUDY ROUTE` banners, and visually inspect LibreOffice/PDF PNG renders whenever modifying tables, charts, or slide text.
3. **Protect Practice Notebooks:** Never reveal solution code or verbatim `# TODO` answers inside `09_Practice_And_Solutions_CrestPay/Practice_Notebooks/` or its Practice coaching notes (`"is_practice": True`).
4. **Never Store Credentials:** Keep API tokens and OAuth files strictly outside Git and Drive (`final_end_to_end_audit.py` + secret regex scans must return `0` hits).
5. **Mandatory Going-Forward Dual-Sync Protocol (Every Task):**
   - Preserve every Drive & Google Slides ID via in-place updates (`gdrive mutate update <FILE_ID>`, `gslides mutate raw-batch <PRES_ID>`).
   - After ANY edit to slides, notebooks, Word guides, or source scripts, **always sync all mirrors before finishing**:
     1. **Slides:** Update Google Slides (`update_gslides_final.py` / `apply_cross_slide_upgrades.py`) → refresh `gslides_cache/Mod1..7.json` → re-export `.pptx` & `.pdf` (`export_all_7_decks.py`).
     2. **Notebooks & Word Docs:** Run `build_notebook_speaker_notes.py` + `sync_notes_to_drive.py` and `sync_all_drive_deliverables.py` (plus `build_start_here_batch.py` + `gdocs mutate batch` for Roadmap Doc `1sNOS0H45TGHXhwbZElRAujF1CdiamE_hNla1vgkTqj0`).
     3. **Build Toolkit:** Copy changed scripts/docs into `_Build_Toolkit_And_Agent_Handoff/` and sync Drive folder `1OpE7e7G8Tg_4wz9JtxHjbOxsxCz-ttGG` cleanly via `upload_handoff_to_drive.py`.
     4. **Audits & Git Push:** Pass `final_end_to_end_audit.py` + `validate_repo_links.py` (`0` errors) and push cleanly to `origin/main`.
6. **Mandatory Context & Prompt Upload After Every Conversation ("Snapshot Handoff Rule"):**
   - Before ending **every substantive conversation**, ALWAYS update `_Build_Toolkit_And_Agent_Handoff/AGENT_HANDOFF_CONTEXT.md` and `_Build_Toolkit_And_Agent_Handoff/NEXT_AGENT_PROMPT.md` with the latest workspace state, verified timestamps/commit IDs, design decisions, user preferences, and open/next steps.
   - Sync both files into `/home/antigravity/work/`, run `final_end_to_end_audit.py` + `validate_repo_links.py`, execute `upload_handoff_to_drive.py` (updating `AGENT_HANDOFF_CONTEXT.md`, `NEXT_AGENT_PROMPT.md`, and `_Build_Toolkit_And_Agent_Handoff.zip` in place on Google Drive folder `1OpE7e7G8Tg_4wz9JtxHjbOxsxCz-ttGG`), and commit + push to `origin/main` so any future agent can resume seamlessly across token limits or new threads.
7. **Cross-Slide "Why This Choice vs. Alternatives" Narrative Standard (`Mod1`–`Mod7`):**
   - Never restrict metric, model, or engineering rationale solely to an overview slide (such as Slide 2). Across **all relevant slides and 4-paragraph read-aloud speaker notes**, explain both **why** the selected technique/metric fits the P&L and regulatory mandate AND **why competing alternatives mislead or fail**:
     - **CFO Spend (`LassoCV`, `R² = 0.9811`, `RMSE = $447`, `WAPE = 7.31%`):** Contrast why `L1` Lasso solves collinearity (`r = +0.999`, `VIF = 15.19`) cleanly; why `R²` alone is unitless and inflates on extra columns; why `RMSE` penalizes large VIP forecast misses harder than `MAE ($358)` alone; and why `MAPE` breaks near `$0` dormant accounts (`WAPE` safeguard).
     - **CRO Risk (`Logistic Regression`, `ROC-AUC = 0.8478`, `-53.0%` loss cut):** Contrast why plain `Accuracy` fails catastrophically under `$5,000 FP vs. $150 FN` (`33.3×`) asymmetry and `~3%` real-world prime base rates (`97%` dummy accuracy, `0%` defaults caught); why `ROC-AUC` separates ranking quality from policy cutoff tuning (`0.50 → 0.80`); and why `PR-AUC (0.9123)` + `Brier (0.1367)` + `SR 11-7 / ECOA` transparency matter alongside `Random Forest (d=6)`.
     - **CMO Personas (`K-Means K=4`, `Silhouette = 0.5672`, `ARI = 0.9946`, `PSI`):** Contrast why supervised metrics (`Accuracy`, `R²`) do not apply during training; why unscaled clustering collapses (`ARI = 0.5404`); why raw minimum `Inertia (SSE)` trivially favors `K=N`; and why blindly maximizing `Silhouette` (`K=2 = 0.6398`) merges distinct behavioral tribes, whereas pairing `Silhouette (0.5672)` + `-65.0%` Elbow knee + `ARI` + `PSI` produces actionable segments.
8. **User Communication Coaching Preference (Going Forward):**
   - When responding directly to the user in collaborative turns, **first rephrase the user's message** into clean, natural written English (e.g., concise + executive polish) to help strengthen their written communication skills, and then proceed to brainstorming or execution.

---

## 5. Current Completed Snapshot (As of `2027-01-02`)

- **Cross-Slide "Why This Choice vs. Alternatives" Rollout (`Mod1`–`Mod7`) — COMPLETE & LIVE:**
  - Applied idempotently across all `7` live Google Slides decks (`Mod1_50Slides`–`Mod7_50Slides`) via `apply_cross_slide_upgrades.py`: **`334 / 350` slides (`Mod1 48`, `Mod2 48`, `Mod3 49`, `Mod4 44`, `Mod5 49`, `Mod6 50`, `Mod7 46`)** now explicitly weave chosen methods/metrics vs. rejected alternatives across Slide 2 mandate cards (`Why Not Alternatives:`), bottom callouts, tables, and 4-paragraph speaker notes (`123` notes rewritten in `mod1_notes.py`–`mod7_notes.py`, all `350/350` verified with `0` stage cues and `0` markdown).
  - **Table & Metric Parity Fixes Applied:** Reconciled `Mod5 S05` 6-model table (`12` cells aligned 100% with NB05/Coursebook Table 10, including Ridge `0.9809`, Lasso `Adj R² = 0.9802`, ElasticNet `α=0.01 / l1=0.95`, and Clean OLS Max `$6,566`), fixed `Mod5 S16` (`VIF=15.19 twin split + Adj 0.9802`) and `S19` (`0.9802`), updated `$6,496 -> $6,566` across `Mod4`/`Mod5`, and verified `Mod7 S10/S15` exact WCSS drops (`-49.7% → -30.2% → -17.6%`, `CH=2,424.8`, `DB=0.6309`).
  - Re-exported all `14` `.pptx` and `.pdf` slide decks (`Mod1_50Slides`–`Mod7_50Slides`) into GitHub.
- **Coursebook, Textbooks & Binder Alignment — COMPLETE & SYNCED:**
  - Updated `Master_Coursebook_Ch0_Ch7_Unified.docx` (§7.3 Cross-Module Selection Contract, preserving audit `Table 12` index), `Phase3_Ch3_NovaPay_Apex_Textbook_v2.docx` (§3.6), `Phase1_Ch0_Ch1_NovaPay_Apex_Textbook.docx` (§1.7), `Phase2_Ch2_NovaPay_Apex_Textbook.docx` (§2.10), and `Master_Instructor_Binder_Mod1_Mod7.docx` (§3), and synced deliverables in place on Google Drive.
- **Visual & Programmatic Verification:** Rendered modified slides (`Mod1`–`Mod7`) and `.docx` tail pages (`libreoffice` + `pdftoppm`) and visually confirmed clean layout with zero clipping/overlap; `final_end_to_end_audit.py` + `validate_repo_links.py` passed with **`0` errors** (`28` notebooks, `23` `.docx`, `7` `.pptx`, `7` cached Google Slides JSONs).
- **Project & GitHub Push Environment Active:** Conversation moved into Project `NovaPay x Apex National Bank Analytics Program` (`f64eb083-a578-41de-bc64-b41ff0e3e6be`) with `nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program` attached (`github/repo`), enabling full clone/pull/push automation (`origin/main` updated live starting from `d1f5b78`). Ready cleanly for any follow-on requests!


#!/usr/bin/env python3
"""
1. Validates all 350 pure read-aloud speaker notes in mod1_notes.py..mod7_notes.py.
2. Applies 5 data typo fixes + clear CASE STUDY eyebrows/roadmaps + all 350 spoken notes
   directly to the 7 live Google Slides decks via `gslides mutate raw-batch`.
3. Refreshes `/home/antigravity/work/gslides_cache/Mod1.json..Mod7.json`.
"""
import importlib.util
import json
import os
import re
import subprocess
import time

WORK = "/home/antigravity/work"
CACHE = f"{WORK}/gslides_cache"
BATCH_DIR = f"{WORK}/batches_v2"
os.makedirs(BATCH_DIR, exist_ok=True)

DECKS = {
    1: "11nPswPQJpDoPvlLuCZzhBxqhbg_dq1zuqtAtuAP4FX8",
    2: "1gO-N-ftTBHcfI7yFBMKwSACRN7sO0gY0pDy5erpTCYM",
    3: "1orxtkSrbHFQk6aSAOuxmnlI0fj-NOo8aqbOXfsGix18",
    4: "1Dss6yEFDLU2Ebia-y2kLw4VfFZL5ULVq8haTXvfi000",
    5: "1V0qBob3cAWbkQqyExygbCziS--sHyd_0JEYH9r9PQB0",
    6: "10bn3vc5Tj70BkpddNCLeJUUhn61JLRBWHqMHQAvFyKE",
    7: "1NCPQwZWeslgEc9XhUjXBWNHP9p9K65_HcadhPk66be0",
}

BAD_PAT = re.compile(
    r'0\.8463|0\.846\b|133,150|133K\b|67,650|67\.7K\b|65,500|49%|49\.2%|70\.8%|67\.73%|'
    r'0\.7908|0\.8161|76\.4%|14\.17|0\.9452|0\.9423|\$761|1,178|10\.81%|0\.5794|0\.579\b|'
    r'0\.9915|0\.992\b|0\.9794|0\.979\b|0\.9819|1,828|673\b|74\.7%|78\.1%|257\b|330\b|'
    r'30\.3%|77\.9K|3,472|2,590|1\.15M|α=25|alpha=25|15\.88%|120 l|5,180|0\.5482|\bVisa\b|'
    r'29\.2\b|4\.4 points|max_depth=8|47\.32\.9%',
    re.I
)
STRICT_STAGE = re.compile(
    r'^(Notice|Verify|Check|Inspect|Observe|Examine|Examining|Review|Reviewing|Stepping back|'
    r'Visualizing|Scan down|Trace|Compute|Think carefully|Remember|Keep |Look |Consider |'
    r'Directly |This \d+|Here on Slide|Using our|Ask the room|Have learners|Tell participants|'
    r'Point out|Walk learners|Highlight|SAY:|SHOW:|ASK:)',
    re.I
)

# Exact page-scoped substring replacements: (mod_num, slide_num) -> [(old_exact, new_exact), ...]
BODY_PATCHES = {
    # Mod 1: Data typo fixes + unmistakable CASE STUDY labels
    (1, 2): [
        ("MODULE 1 • EXECUTIVE OPENING SCENARIO", "CASE STUDY BRIEFING • NOVAPAY × APEX"),
        ("ARCHITECTURAL RULE:  Great data scientists NEVER open scikit-learn in Minute 5. Module 1 translates CFO, CRO, and CMO pain into formal CRISP-DM charters before writing a single predictive model.",
         "CASE STUDY ROADMAP: Scenario & Mandates (S2) → 4-Table Schema (S6–S7) → Four-Party P&L & Tiers (S8–S14) → Live Lab 01 (S29–S32) → Boardroom Debates (S37–S43)."),
    ],
    (1, 6): [("MASTER SCHEMA • PRIMARY TABLE", "CASE STUDY DATA • PRIMARY TABLE")],
    (1, 7): [("MASTER SCHEMA • MULTI-TABLE ARCHITECTURE", "CASE STUDY DATA • 4-TABLE WAREHOUSE")],
    (1, 8): [("MODULE 1 • BUSINESS UNDERSTANDING", "CASE STUDY P&L • FOUR-PARTY ECONOMICS")],
    (1, 9): [("MODULE 1 • DESCRIPTIVE SNAPSHOT", "CASE STUDY P&L • BASELINE SNAPSHOT")],
    (1, 10): [("MODULE 1 • UNIT ECONOMICS", "CASE STUDY P&L • COST ASYMMETRY (33.3×)")],
    (1, 11): [("MODULE 1 • PORTFOLIO SEGMENTATION", "CASE STUDY TIERS • INFINITE VS. PLATINUM")],
    (1, 12): [("MODULE 1 • VISUAL DIAGNOSTICS", "CASE STUDY VISUAL • SPEND VS. DEFAULT")],
    (1, 13): [
        ("MODULE 1 • CONCENTRATION ANALYSIS", "CASE STUDY PARETO • LOSS CONCENTRATION"),
        ("Pareto Concentration: 61% of Cards Drive 82.0% of Defaults", "Pareto Concentration: 61% of Cards Drive 81.2% of Defaults"),
        ("250 / 308 (82.0%)", "250 / 308 (81.2%)"),
    ],
    (1, 14): [
        ("MODULE 1 • TRANSACTION LEDGER", "CASE STUDY LEDGER • 6,000 Q1 TXNS"),
        ("Contactless: 47.32.9%", "Contactless: 47.33%"),
    ],
    (1, 27): [("MODULE 1 • PROBLEM FRAMING WORKSHOP", "CASE STUDY FRAMING • C-SUITE ML SPEC")],
    (1, 29): [("CLOUD LAB WALKTHROUGH • CELL 1", "CASE STUDY LAB 01 • CELL 1")],
    (1, 30): [("CLOUD LAB WALKTHROUGH • CELLS 3–4", "CASE STUDY LAB 01 • CELLS 3–4")],
    (1, 31): [("CLOUD LAB WALKTHROUGH • CELLS 5–6", "CASE STUDY LAB 01 • CELLS 5–6")],
    (1, 32): [("CLOUD LAB WALKTHROUGH • CELL 7", "CASE STUDY LAB 01 • CELL 7")],

    # Mod 2: Case study route on Slide 2 + Case study eyebrows
    (2, 2): [
        ("FACILITATOR PACING RULE:  Enforce hard stops at 00:55, 01:50, and 02:55 so Hour 4 still preserves 28 full minutes for the hands-on Capstone Lab (Cell 11) and all 12 certification exam checkpoints.",
         "CASE STUDY ROUTE: Pricing Logic (S5–S6) → +18.48% YoY (S9) → 79 Platinum (S17) → Join Trap 1,000→996 (S19) → Charts (S23–S25) → NB02 Lab (S27–S28). Hard stops: 00:55 / 01:50 / 02:55."),
    ],
    (2, 17): [("HOUR 3 • COHORT FILTERING & GROUPBY", "CASE STUDY • COHORT FILTERING & GROUPBY")],
    (2, 19): [("HOUR 3 • JOIN INTEGRITY CASE STUDY", "CASE STUDY • JOIN INTEGRITY (1,000 → 996)")],
    (2, 25): [("HOUR 4 • EXECUTIVE CATEGORY & CHANNEL MATRIX", "CASE STUDY • CATEGORY & CHANNEL MATRIX")],
    (2, 27): [("HOUR 4 • HANDS-ON CAPSTONE LAB (CELL 11)", "CASE STUDY LAB 02 • CAPSTONE CHALLENGE (CELL 11)")],
    (2, 28): [("HOUR 4 • VERIFIED LAB OUTPUTS", "CASE STUDY LAB 02 • VERIFIED OUTPUTS")],

    # Mod 3: Case study route on Slide 2 + Case study eyebrows
    (3, 2): [
        ("MODULE GOAL:  By Minute 60, every analyst must diagnose dataset skew, select resistant vs sensitive stats, compute Pearson vs Spearman bounds, and state all 3 Module 4 repair mandates.",
         "CASE STUDY ROUTE: Portfolio Stats (S3) → Tier Skew (S5) → Classic Cashback Case (S6) → Outlier Test (S9) → Risk Corr r=−0.559 (S17) → NB03 Lab (S20–S24) → Mod 4 Handoff."),
    ],
    (3, 3): [("MODULE 3 • PORTFOLIO TELEMETRY DASHBOARD", "CASE STUDY • PORTFOLIO TELEMETRY DASHBOARD")],
    (3, 5): [("BLOCK 1 • SEGMENT CENTRAL TENDENCY", "CASE STUDY • SEGMENT CENTRAL TENDENCY")],
    (3, 6): [("BLOCK 1 • BUSINESS CASE STUDY", "CASE STUDY • CLASSIC CASHBACK TRAP")],
    (3, 9): [("BLOCK 2 • EMPIRICAL OUTLIER EXPERIMENT (EXAM Q15)", "CASE STUDY • OUTLIER DISPERSION STRESS TEST (Q15)")],
    (3, 17): [("BLOCK 4 • DUAL PORTFOLIO DISCOVERY", "CASE STUDY • CRO UTIL SIGNAL & MOD 5 VIF ALERT")],
    (3, 23): [("MODULE 3 • IN-CLASS STATISTICAL LAB", "CASE STUDY LAB 03 • STATISTICAL DRILL")],
    (3, 24): [("MODULE 3 • VERIFIED LAB OUTPUTS", "CASE STUDY LAB 03 • VERIFIED OUTPUTS")],

    # Mod 4: Case study route on Slide 2 + typo S37 (~32.9% -> ~33.3%) + Case study eyebrows
    (4, 2): [
        ("HOUR 7–8 OUTCOME:  By Minute 120, all 1,000 cardholders sit inside a clean, capped, ratio-enriched, one-hot encoded, and leak-free (1000, 17) / (750, p) modeling matrix.",
         "CASE STUDY ROUTE: 9 Bureau NaNs (S3) → VIP IQR Collateral 73.8% vs P99 (S7–S10) → CreditHistory A34 Paradox (S12–S14) → 17-Col Matrix & NB04 Lab (S16–S25)."),
    ],
    (4, 3): [("BLOCK 1 • MISSINGNESS TRIAGE", "CASE STUDY • BUREAU MISSINGNESS TRIAGE (9 NANS)")],
    (4, 7): [("BLOCK 2 • OUTLIER & CATEGORICAL SNAPSHOT", "CASE STUDY • EDA SNAPSHOT (P99 & A34 REVEAL)")],
    (4, 9): [("BLOCK 2 • QUANTIFIED COLLATERAL DAMAGE", "CASE STUDY • GLOBAL IQR COLLATERAL DAMAGE (73.8% VIPs)")],
    (4, 12): [("BLOCK 3 • THE A34 SURVIVORSHIP REVEAL", "CASE STUDY • A34 SURVIVORSHIP REVEAL (81.0% VS 44.1%)")],
    (4, 14): [("BLOCK 3 • DELINQUENCY NON-LINEARITY", "CASE STUDY • DELINQUENCY NON-LINEARITY (4.17× CLIFF)")],
    (4, 16): [("BLOCK 4 • MASTER RATIO CATALOGUE", "CASE STUDY • ENGINEERED BANKING RATIOS")],
    (4, 24): [("MODULE 4 • GUIDED PRACTICE LAB (CELL 11)", "CASE STUDY LAB 04 • FEATURE PREP SPRINT (CELL 11)")],
    (4, 25): [("MODULE 4 • VERIFIED LAB OUTPUTS", "CASE STUDY LAB 04 • VERIFIED OUTPUTS")],
    (4, 37): [("NaN rows (~32.9%)", "NaN rows (~33.3%)")],

    # Mod 5: CFO Mandate route + typo S32 (+32.9% YoY -> +33.0% QoQ) + Case study eyebrows
    (5, 2): [
        ("SINGLE-PARTNER FORECASTING MANDATE:  Remember Module 4: P99 Winsorization ($13,899) and Median Imputation (26.83%) sit directly underneath these R² = 0.9811 spend forecasts!",
         "CASE STUDY (CFO SPEND MANDATE): Benchmark Leaderboard (S3–S8) → WAPE 7.31% (S12) → VIF=15.19 Collinearity (S14–S19) → NB05 Pipeline & Lab (S21–S25) → CFO ROI (S32)."),
    ],
    (5, 3): [("MODULE 5 • CANONICAL CHAMPION SNAPSHOT", "CASE STUDY CFO • LASSOV CHAMPION SNAPSHOT")],
    (5, 5): [("BLOCK 1 • COMPLETE BENCHMARK LEADERBOARD", "CASE STUDY CFO • 6-MODEL BENCHMARK LEADERBOARD")],
    (5, 6): [("BLOCK 1 • ERROR COLLAPSE PROOF", "CASE STUDY CFO • 72% FORECAST ERROR REDUCTION")],
    (5, 12): [("BLOCK 2 • CFO ERROR PERCENTAGE CLINIC", "CASE STUDY CFO • PORTFOLIO WAPE (7.31%) VS. MAPE")],
    (5, 14): [("BLOCK 3 • MULTICOLLINEARITY SHOCK", "CASE STUDY CFO • VIF = 15.19 MULTICOLLINEARITY AUDIT")],
    (5, 19): [("BLOCK 3 • CHAMPION SPOTLIGHT", "CASE STUDY CFO • LASSOCV CHAMPION (R²=0.9811)")],
    (5, 23): [("BLOCK 4 • PRODUCTION CODE WALKTHROUGH", "CASE STUDY LAB 05 • FULL NOTEBOOK PIPELINE")],
    (5, 24): [("MODULE 5 • HANDS-ON REGRESSION LAB", "CASE STUDY LAB 05 • REGRESSION CHALLENGE")],
    (5, 25): [("MODULE 5 • VERIFIED LAB OUTPUTS", "CASE STUDY LAB 05 • VERIFIED OUTPUTS")],
    (5, 32): [
        ("MODULE 5 • CFO BUSINESS PAYOFF", "CASE STUDY CFO • INTERCHANGE PLANNING PAYOFF"),
        ("(+32.9% YoY)", "(+33.0% QoQ)"),
    ],

    # Mod 6: CRO Mandate route + Case study eyebrows
    (6, 2): [
        ("HIGH-STAKES EXAM & CRO MILESTONE:  Module 6 closes out both the highest-ROI business savings ($70,350 on 250 holdout apps!) AND 4 core certification exam checkpoints (Q24–Q27).",
         "CASE STUDY (CRO RISK MANDATE): Classifier Bake-Off (S3–S7) → Cutoff Loss Cut −53.0% (S9–S11) → Depth-15 Overfit Rescue (S14–S15) → SR 11-7/ECOA & NB06 Lab (S20–S25, S33)."),
    ],
    (6, 3): [("MODULE 6 • MASTER BENCHMARK SNAPSHOT", "CASE STUDY CRO • ROC-AUC & LOSS SNAPSHOT")],
    (6, 5): [("HOUR 1 • CANONICAL CLASSIFIER LEADERBOARD", "CASE STUDY CRO • 4-MODEL CLASSIFIER LEADERBOARD")],
    (6, 7): [("HOUR 1 • COST-SENSITIVE DECISION THEORY", "CASE STUDY CRO • SIGMOID MEETS $5,000 ASYMMETRY")],
    (6, 9): [("HOUR 2 • CONFUSION MATRIX TRANSFORMATION", "CASE STUDY CRO • CUTTING FALSE APPROVALS 26 → 11")],
    (6, 10): [("HOUR 2 • PROFIT-CURVE CALIBRATION", "CASE STUDY CRO • CUTOFF SWEEP (0.50 → 0.80)")],
    (6, 14): [("HOUR 3 • OVERFITTING DISASTER (EXAM Q26)", "CASE STUDY CRO • DEPTH-15 TREE OVERFIT SHOCK (Q26)")],
    (6, 20): [("HOUR 4 • REGULATORY COMPLIANCE (SR 11-7 & ECOA)", "CASE STUDY CRO • SR 11-7 & ECOA ADVERSE ACTION")],
    (6, 21): [("HOUR 4 • DEPLOYMENT CALIBRATION (SR 11-7)", "CASE STUDY CRO • 70/30 PRIOR-ODDS RECALIBRATION")],
    (6, 24): [("MODULE 6 • HANDS-ON CRO PRACTICE LAB", "CASE STUDY LAB 06 • CRO RISK CHALLENGE")],
    (6, 25): [("MODULE 6 • VERIFIED LAB OUTPUTS", "CASE STUDY LAB 06 • VERIFIED OUTPUTS")],
    (6, 33): [("MODULE 6 • CRO BOARDROOM BRIEFING", "CASE STUDY CRO • ANNUALIZED $281K/1K LOSS CUT")],

    # Mod 7: CMO Mandate route + typo S20 (53.0% -> 49.6%) + Case study eyebrows
    (7, 2): [
        ("CAPSTONE PACING DISCIPLINE:  Keep lab coding tight through minute 70 so all 4 breakout teams deliver full 60-second pitches and endure live 90-second CRO risk interrogation!",
         "CASE STUDY (CMO PERSONA MANDATE): 3 C-Suite Models (S3) → Scaling Trap (S6–S7) → K=4 Elbow/PCA/Ward (S12–S19) → 4 Personas (S20–S23) → Capstone Pitch & PSI MLOps (S25–S29)."),
    ],
    (7, 3): [("ENTERPRISE ARCHITECTURE • PHASE 4–6", "CASE STUDY SYNTHESIS • ALL 3 C-SUITE ENGINES")],
    (7, 17): [("POST-HOC AUDIT • TARGETS REATTACHED", "CASE STUDY CMO • K=4 PERSONA SCORECARD")],
    (7, 19): [("SINGLE SOURCE OF TRUTH • DATA PACKET", "CASE STUDY CMO • K=4 CANONICAL DATA PACKET")],
    (7, 20): [
        ("PERSONA PLAYBOOK 1/4 • MARGIN ENGINE", "CASE STUDY CMO • PERSONA 1: AFFLUENT TRAVELERS"),
        ("(53.0% pool)", "(49.6% pool)"),
    ],
    (7, 21): [("PERSONA PLAYBOOK 2/4 • CORE PORTFOLIO ENGINE", "CASE STUDY CMO • PERSONA 2: EVERYDAY PRIME")],
    (7, 22): [("PERSONA PLAYBOOK 3/4 • CRO FIREWALL MANDATE", "CASE STUDY CMO • PERSONA 3: HIGH-UTIL REVOLVERS")],
    (7, 23): [("PERSONA PLAYBOOK 4/4 • SURGICAL REACTIVATION", "CASE STUDY CMO • PERSONA 4: DORMANT CARDS")],
    (7, 25): [("BLOCK 3 • 25-MIN EXECUTIVE SIMULATION", "CASE STUDY CAPSTONE • 25-MIN CMO BREAKOUT PITCH")],
    (7, 28): [("MLOPS IN PRACTICE • VISUAL EVIDENCE", "CASE STUDY MLOPS • MONTHLY PSI CREEP & 10% A/B")],
}

# Fix typo on Mod 5 Slide 3 eyebrow above cleanly ("LASSOV" -> "LASSOCV")
BODY_PATCHES[(5, 3)] = [("MODULE 5 • CANONICAL CHAMPION SNAPSHOT", "CASE STUDY CFO • LASSOCV CHAMPION SNAPSHOT")]


def run_with_backoff(cmd, label):
    for idx, w in enumerate([0, 20, 40, 65, 90]):
        if w:
            print(f"  [backoff {w}s retry {idx}] {label}", flush=True)
            time.sleep(w)
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0:
            return r
        msg = (r.stderr or "") + (r.stdout or "")
        if any(k in msg for k in ["403", "429", "Quota", "rateLimit"]):
            continue
        raise RuntimeError(f"Failed ({label}): {msg}")
    raise RuntimeError(f"Exhausted retries: {label}")


def main():
    # Step 1: Validate all 350 notes locally before touching live Google Slides
    for m in range(1, 8):
        spec = importlib.util.spec_from_file_location(f"m{m}", f"{WORK}/mod{m}_notes.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        assert len(mod.NOTES) == 50, f"Mod{m} count={len(mod.NOTES)}"
        for k, (t, s) in mod.NOTES.items():
            paras = [p.strip() for p in s.split("\n\n") if p.strip()]
            assert len(paras) >= 4, f"Mod{m} S{k} paras={len(paras)}"
            assert len(s) >= 950 and len(s.split()) >= 150, f"Mod{m} S{k} len={len(s)} words={len(s.split())}"
            assert "`" not in s and "**" not in s, f"Mod{m} S{k} markdown leak"
            assert not BAD_PAT.search(s), f"Mod{m} S{k} BAD_PAT: {BAD_PAT.findall(s)}"
            for p in paras:
                assert not STRICT_STAGE.search(p), f"Mod{m} S{k} commentary: {p[:80]}"
    print("PREFLIGHT OK: All 350/350 speaker notes verified cleanly.")

    # Step 2: Build raw-batch JSON per deck & validate target substrings exist in cache
    for m in range(1, 8):
        data = json.load(open(f"{CACHE}/Mod{m}.json"))
        spec = importlib.util.spec_from_file_location(f"m{m}", f"{WORK}/mod{m}_notes.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        reqs = []
        for idx, sl in enumerate(data["slides"], 1):
            sid = sl["objectId"]
            # Check body patches for (m, idx)
            if (m, idx) in BODY_PATCHES:
                slide_text = "\n".join(
                    ["".join(te["textRun"].get("content", "") for te in el["shape"].get("text", {}).get("textElements", []) if "textRun" in te)
                     for el in sl.get("pageElements", []) if "shape" in el]
                    + ["".join(te["textRun"].get("content", "") for te in c.get("text", {}).get("textElements", []) if "textRun" in te)
                       for el in sl.get("pageElements", []) if "table" in el
                       for r in el["table"].get("tableRows", []) for c in r.get("tableCells", [])]
                )
                for old_s, new_s in BODY_PATCHES[(m, idx)]:
                    if old_s not in slide_text:
                        raise RuntimeError(f"Missing target substring on Mod{m} S{idx:02d}: {old_s!r}")
                    reqs.append({
                        "replaceAllText": {
                            "containsText": {"text": old_s, "matchCase": True},
                            "replaceText": new_s,
                            "pageObjectIds": [sid],
                        }
                    })
            # Replace speaker notes cleanly
            noid = sl["slideProperties"]["notesPage"]["notesProperties"]["speakerNotesObjectId"]
            raw_cur = ""
            for nel in sl["slideProperties"]["notesPage"]["pageElements"]:
                if nel["objectId"] == noid:
                    raw_cur = "".join(te["textRun"]["content"] for te in nel.get("shape", {}).get("text", {}).get("textElements", []) if "textRun" in te)
            if raw_cur.strip():
                reqs.append({"deleteText": {"objectId": noid, "textRange": {"type": "ALL"}}})
            clean_note = mod.NOTES[idx][1].strip()
            reqs.append({"insertText": {"objectId": noid, "insertionIndex": 0, "text": clean_note}})
        bpath = f"{BATCH_DIR}/mod{m}_batch.json"
        with open(bpath, "w") as f:
            json.dump({"requests": reqs}, f)
        print(f"Built batch Mod{m}: {len(reqs)} requests -> {bpath}")

    # Step 3: Execute raw-batch across Mod1..Mod7
    for m in range(1, 8):
        pid = DECKS[m]
        bpath = f"{BATCH_DIR}/mod{m}_batch.json"
        run_with_backoff(["gslides", "mutate", "raw-batch", pid, "-f", bpath], f"raw-batch Mod{m}")
        print(f"UPDATED live Google Slides Mod{m} ({pid})", flush=True)
        time.sleep(3.5)

    # Step 4: Refresh gslides_cache/Mod1..7.json and verify live state
    for m in range(1, 8):
        pid = DECKS[m]
        r = run_with_backoff(["gslides", "readonly", "info", pid, "--json"], f"cache Mod{m}")
        with open(f"{CACHE}/Mod{m}.json", "w") as f:
            f.write(r.stdout)
        d = json.loads(r.stdout)
        assert len(d["slides"]) == 50
        for idx, sl in enumerate(d["slides"], 1):
            noid = sl["slideProperties"]["notesPage"]["notesProperties"]["speakerNotesObjectId"]
            nt = ""
            for nel in sl["slideProperties"]["notesPage"]["pageElements"]:
                if nel["objectId"] == noid:
                    nt = "".join(te["textRun"]["content"] for te in nel.get("shape", {}).get("text", {}).get("textElements", []) if "textRun" in te).strip()
            paras = [p.strip() for p in nt.split("\n\n") if p.strip()]
            assert len(paras) >= 4, f"Live Mod{m} S{idx} paras={len(paras)}"
            assert "`" not in nt and "**" not in nt, f"Live Mod{m} S{idx} markdown leak"
            assert not BAD_PAT.search(nt), f"Live Mod{m} S{idx} BAD_PAT leak"
        print(f"VERIFIED LIVE CACHE Mod{m}: 50/50 slides clean.", flush=True)
        time.sleep(3.0)

    print("ALL 7 GOOGLE SLIDES DECKS UPDATED AND VERIFIED!")


if __name__ == "__main__":
    main()

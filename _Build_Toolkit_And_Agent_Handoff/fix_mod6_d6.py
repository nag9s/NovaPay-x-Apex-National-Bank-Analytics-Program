import json, subprocess, time

PID = "10bn3vc5Tj70BkpddNCLeJUUhn61JLRBWHqMHQAvFyKE"
d6 = json.load(open("/home/antigravity/work/gslides_cache/Mod6.json"))
reqs = []
for idx, old_s, new_s in [
    (2, "200 trees d=8", "200 trees d=6"),
    (17, "How 200 Trees (d=8)", "How 200 Trees (d=6)"),
    (32, "(200 Trees, d=8)", "(200 Trees, d=6)"),
]:
    sid = d6["slides"][idx - 1]["objectId"]
    reqs.append({
        "replaceAllText": {
            "containsText": {"text": old_s, "matchCase": True},
            "replaceText": new_s,
            "pageObjectIds": [sid],
        }
    })
with open("/home/antigravity/work/batches_v2/mod6_d6_patch.json", "w") as f:
    json.dump({"requests": reqs}, f)

def run_backoff(cmd, label):
    for i, w in enumerate([0, 30, 60, 90]):
        if w: time.sleep(w)
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0:
            print(f"OK: {label}", flush=True)
            return r
        print(f"Retry {i+1} ({label}): {r.stderr.strip()[:120]}", flush=True)
    raise RuntimeError(label)

REPO = "/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program"
run_backoff(["gslides", "mutate", "raw-batch", PID, "-f", "/home/antigravity/work/batches_v2/mod6_d6_patch.json"], "Patch Mod6 d=6")
time.sleep(5)
r = run_backoff(["gslides", "readonly", "info", PID, "--json"], "Cache Mod6.json")
with open("/home/antigravity/work/gslides_cache/Mod6.json", "w") as f:
    f.write(r.stdout)
time.sleep(15)
run_backoff(["gslides", "readonly", "export", PID, f"{REPO}/06_Mod6_Default_Risk_Classification/Mod6_50Slides.pptx", "--format", "pptx"], "Export Mod6.pptx")
time.sleep(32)
run_backoff(["gslides", "readonly", "export", PID, f"{REPO}/06_Mod6_Default_Risk_Classification/Mod6_50Slides.pdf", "--format", "pdf"], "Export Mod6.pdf")

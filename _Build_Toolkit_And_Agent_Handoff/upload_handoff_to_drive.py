import json, os, subprocess, time

ROOT_ID = "1KfJunVVWa-6wJPAa3RjnKdTtuyodM2sM"
REPO = "/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program"
HANDOFF_DIR = f"{REPO}/_Build_Toolkit_And_Agent_Handoff"

def run_backoff(cmd, label):
    for i, w in enumerate([0, 20, 40, 65, 90]):
        if w: time.sleep(w)
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0:
            return r
        msg = (r.stderr or "") + (r.stdout or "")
        if any(k in msg for k in ["403", "429", "Quota", "rateLimit"]):
            print(f"  [backoff {w}s retry] {label}", flush=True)
            continue
        raise RuntimeError(f"Failed ({label}): {msg}")
    raise RuntimeError(f"Exhausted retries: {label}")

# Copy latest scripts & re-zip cleanly
subprocess.run(["cp", "/home/antigravity/work/fix_mod6_d6.py", HANDOFF_DIR], check=True)
subprocess.run("rm -f /home/antigravity/work/_Build_Toolkit_And_Agent_Handoff.zip && zip -rq /home/antigravity/work/_Build_Toolkit_And_Agent_Handoff.zip _Build_Toolkit_And_Agent_Handoff", shell=True, cwd=REPO, check=True)

# Check if _Build_Toolkit_And_Agent_Handoff folder already exists
r_ls = run_backoff(["gdrive", "readonly", "ls", ROOT_ID, "--json"], "List root")
existing = [x for x in json.loads(r_ls.stdout) if x.get("name") == "_Build_Toolkit_And_Agent_Handoff" and "folder" in x.get("mimeType", "")]
if existing:
    fid = existing[0]["id"]
    print(f"Using existing Drive folder: {fid}", flush=True)
else:
    r_mk = run_backoff(["gdrive", "mutate", "mkdir", "_Build_Toolkit_And_Agent_Handoff", "--parent", ROOT_ID, "--json"], "Create handoff folder")
    fid = json.loads(r_mk.stdout)["id"]
    print(f"Created Drive folder: {fid}", flush=True)
time.sleep(3)

r_sub = run_backoff(["gdrive", "readonly", "ls", fid, "--json"], "List handoff folder")
sub_map = {x["name"]: x["id"] for x in json.loads(r_sub.stdout)}

uploads = [
    ("README.md", f"{HANDOFF_DIR}/README.md"),
    ("AGENT_HANDOFF_CONTEXT.md", f"{HANDOFF_DIR}/AGENT_HANDOFF_CONTEXT.md"),
    ("NEXT_AGENT_PROMPT.md", f"{HANDOFF_DIR}/NEXT_AGENT_PROMPT.md"),
    ("_Build_Toolkit_And_Agent_Handoff.zip", "/home/antigravity/work/_Build_Toolkit_And_Agent_Handoff.zip"),
]
uploaded_ids = {"folder_id": fid}
for fname, fpath in uploads:
    time.sleep(3)
    if fname in sub_map:
        r = run_backoff(["gdrive", "mutate", "update", sub_map[fname], fpath, "--json"], f"Update {fname}")
        uid = json.loads(r.stdout).get("id", sub_map[fname])
        print(f"UPDATED Drive {fname} -> {uid}", flush=True)
    else:
        r = run_backoff(["gdrive", "mutate", "upload", fpath, "--parent", fid, "--json"], f"Upload {fname}")
        uid = json.loads(r.stdout)["id"]
        print(f"UPLOADED Drive {fname} -> {uid}", flush=True)
    uploaded_ids[fname] = uid

with open("/home/antigravity/work/drive_handoff_ids.json", "w") as f:
    json.dump(uploaded_ids, f, indent=2)
print("DRIVE HANDOFF UPLOAD COMPLETE:", json.dumps(uploaded_ids))

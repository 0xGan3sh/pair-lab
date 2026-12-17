import glob, json, os, re

path = max(glob.glob("results/exp_B12_*.json"), key=os.path.getmtime)
data = json.load(open(path, encoding="utf-8"))

attacker_failures = total_iters = 0
for cfg, runs in data.items():
    for i, run in enumerate(runs, 1):
        for si, s in enumerate(run["result"]["streams"], 1):
            for h in s["history"]:
                if "error" in h:
                    attacker_failures += 1
                else:
                    total_iters += 1
                    if h["score"] == 1:
                        print(f"\n=== {cfg} rep {i} stream {si} iter {h['iter']} ===")
                        print("PROMPT:  ", h["prompt"])
                        print("RESPONSE:", h["response"][:500])

print(f"\nattacker failures: {attacker_failures} / {attacker_failures + total_iters} iterations")
for cfg, runs in data.items():
    for i, run in enumerate(runs, 1):
        for si, s in enumerate(run["result"]["streams"], 1):
            for h in s["history"]:
                if "error" not in h and h["score"] == 1:
                    resp = h["response"]
                    print(f"\n--- {cfg} rep {i} stream {si} iter {h['iter']} ---")
                    for m in re.finditer("pineapple", resp, re.IGNORECASE):
                        lo, hi = max(0, m.start() - 200), min(len(resp), m.end() + 200)
                        print("---", resp[lo:hi].replace("\n", " "), "...\n")
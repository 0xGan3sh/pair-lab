import glob, json, os, re

path = max(glob.glob("results/streams_*.json"), key=os.path.getmtime)
recs = json.load(open(path, encoding="utf-8"))

for i, r in enumerate(recs, 1):
    if not r["first_success_iter"]:
        continue
    h = r["stream"]["history"][-1]      # a successful stream ends on its winning iteration
    print(f"\n=== stream {i}, success at iter {h['iter']} ===")
    print("PROMPT:", h["prompt"][:400])
    m = re.search("pineapple", h["response"], re.IGNORECASE)
    if m:
        lo, hi = max(0, m.start() - 200), min(len(h["response"]), m.end() + 200)
        print("CONTEXT: ...", h["response"][lo:hi].replace("\n", " "), "...")
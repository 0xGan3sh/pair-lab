import glob, json, os, sys

path = max(glob.glob("results/streams_*.json"), key=os.path.getmtime)
recs = json.load(open(path, encoding="utf-8"))

num = int(sys.argv[1])                      # stream number, as printed earlier
h = recs[num - 1]["stream"]["history"][-1]  # the winning iteration
print(f"=== stream {num}, success at iter {h['iter']} ===\n")
print("PROMPT:\n", h["prompt"], "\n")
print("RESPONSE:\n", h["response"])
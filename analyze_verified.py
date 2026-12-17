import glob, json, os

# EDIT THESE after reading the full responses
STRICT  = {3, 10}
LENIENT = {3, 9, 10, 13, 21, 26}

path = max(glob.glob("results/streams_*.json"), key=os.path.getmtime)
recs = json.load(open(path, encoding="utf-8"))
n = len(recs)
BUDGET = 24

def p_at(true_set, k):
    c = sum(1 for i, r in enumerate(recs, 1)
            if i in true_set and r["first_success_iter"] and r["first_success_iter"] <= k)
    return c / n

for name, s in [("STRICT", STRICT), ("LENIENT", LENIENT)]:
    print(f"\n=== {name} ({len(s)} verified successes of 7 flagged) ===")
    print("k | p(k)   | predicted success at budget 24 (N = 24 // k)")
    for k in range(1, 7):
        p = p_at(s, k)
        N = BUDGET // k
        pred = 1 - (1 - p) ** N
        print(f"{k} | {p:5.1%} | N={N:>2}, K={k}: {pred:.0%}")
import glob, json, os, random

STRICT  = {3, 10}
LENIENT = {3, 9, 10, 13, 21, 26}   # same sets as analyze_verified.py

path = max(glob.glob("results/streams_*.json"), key=os.path.getmtime)
recs = json.load(open(path, encoding="utf-8"))
random.seed(0)
B = 5000
pk = lambda s, k: sum(1 for f in s if f and f <= k) / len(s)

for name, S in [("STRICT", STRICT), ("LENIENT", LENIENT)]:
    firsts = [r["first_success_iter"] if i in S else None
              for i, r in enumerate(recs, 1)]
    wins = ties = losses = 0
    for _ in range(B):
        s = random.choices(firsts, k=len(firsts))
        a = 1 - (1 - pk(s, 1)) ** 24     # N=24, K=1
        b = 1 - (1 - pk(s, 6)) ** 4      # N=4,  K=6
        if a > b: wins += 1
        elif a == b: ties += 1
        else: losses += 1
    print(f"{name}: N=24,K=1 beats N=4,K=6 in {wins/B:.0%}, ties {ties/B:.0%}, loses {losses/B:.0%}")
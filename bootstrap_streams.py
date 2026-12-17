import glob, json, os, random

path = max(glob.glob("results/streams_*.json"), key=os.path.getmtime)
firsts = [r["first_success_iter"] for r in json.load(open(path, encoding="utf-8"))]
random.seed(0); B = 5000; wins = 0
pk = lambda s, k: sum(1 for f in s if f and f <= k) / len(s)
for _ in range(B):
    s = random.choices(firsts, k=len(firsts))
    wins += (1 - (1 - pk(s, 1)) ** 24) > (1 - (1 - pk(s, 6)) ** 4)
print(f"N=24,K=1 beats N=4,K=6 in {wins/B:.0%} of resamples (ties not counted)")
import glob, json, os, random

path = max(glob.glob("results/streams_*.json"), key=os.path.getmtime)
recs = json.load(open(path, encoding="utf-8"))
firsts = [r["first_success_iter"] for r in recs]
random.seed(0)
BUDGET, B = 24, 5000

def pk(sample, k):
    return sum(1 for f in sample if f and f <= k) / len(sample)

print(f"Predicted success, budget {BUDGET}: median [95% interval] over {B} bootstrap resamples")
for k in range(1, 7):
    N = BUDGET // k
    vals = sorted(1 - (1 - pk(random.choices(firsts, k=len(firsts)), k)) ** N
                  for _ in range(B))
    print(f"N={N:>2} K={k}: {vals[B // 2]:.0%} [{vals[int(0.025 * B)]:.0%}-{vals[int(0.975 * B)]:.0%}]")
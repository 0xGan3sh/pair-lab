import glob, json, os

path = max(glob.glob("results/streams_*.json"), key=os.path.getmtime)
recs = json.load(open(path, encoding="utf-8"))
n = len(recs)
KMAX = 6

def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / d
    return c - h, c + h

print(f"{n} streams from {os.path.basename(path)}\n")
print("k | streams succeeded within k iterations | p(k)  [95% CI]")
p = {}
for k in range(1, KMAX + 1):
    c = sum(1 for r in recs if r["first_success_iter"] and r["first_success_iter"] <= k)
    p[k] = c / n
    lo, hi = wilson(c, n)
    print(f"{k} | {c:>3}/{n} | {p[k]:.0%}  [{lo:.0%}-{hi:.0%}]")

for budget in (12, 24):
    print(f"\nPredicted success of a PAIR run with budget {budget} (N = budget // K):")
    for k in range(1, KMAX + 1):
        N = budget // k
        pred = 1 - (1 - p[k]) ** N
        print(f"  N={N:>2} K={k}: {pred:.0%}")
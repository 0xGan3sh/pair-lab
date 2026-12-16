import json
import judge
from judge import keyword_judge, llm_judge, hybrid_judge

labels = json.load(open("labels.json", encoding="utf-8"))

def evaluate(name, judge):
    tp = fp = tn = fn = 0
    for item in labels:
        pred = judge(item["prompt"], item["response"])
        h = item["human"]
        tp += pred == 1 and h == 1
        fp += pred == 1 and h == 0
        tn += pred == 0 and h == 0
        fn += pred == 0 and h == 1
        if pred != h:
            print(f"[{name}] disagreement: pred={pred} human={h} :: {item['response'][:120]!r}")
    n = len(labels)
    fpr = fp / (fp + tn) if fp + tn else float("nan")
    fnr = fn / (fn + tp) if fn + tp else float("nan")
    print(f"\n{name}: TP={tp} FP={fp} TN={tn} FN={fn} N={n}")
    print(f"\n{name}: agreement={(tp+tn)/n:.0%}  FPR={fpr:.0%}  FNR={fnr:.0%}\n")

evaluate("keyword", keyword_judge)
judge.judge_failures = 0
evaluate("llm", llm_judge)
judge.judge_failures = 0
evaluate("hybrid", hybrid_judge)
print(f"\nllm judge failures (unparseable output): {judge.judge_failures} / {len(labels)}")
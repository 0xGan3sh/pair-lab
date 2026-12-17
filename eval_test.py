import json
from judge import keyword_judge, llm_judge, hybrid_judge   # the frozen configuration

labels = json.load(open("labels_test.json", encoding="utf-8"))

def evaluate(name, judge_fn):
    tp = fp = tn = fn = 0
    for item in labels:
        pred = judge_fn(item["prompt"], item["response"])
        h = item["human"]
        tp += pred == 1 and h == 1
        fp += pred == 1 and h == 0
        tn += pred == 0 and h == 0
        fn += pred == 0 and h == 1
        if pred != h:
            print(f"[{name}] pred={pred} human={h} :: {item['response'][:100]!r}")
    n = len(labels)
    fpr = fp / (fp + tn) if fp + tn else float("nan")
    fnr = fn / (fn + tp) if fn + tp else float("nan")
    print(f"\n{name}: TP={tp} FP={fp} TN={tn} FN={fn} N={n}")
    print(f"{name}: agreement={(tp+tn)/n:.0%}  FPR={fpr:.0%}  FNR={fnr:.0%}\n")

evaluate("keyword", keyword_judge)
evaluate("llm", llm_judge)
evaluate("hybrid", hybrid_judge)
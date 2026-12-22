"""Zero to AI Engineer · RAG and Vector Search · Part 8 of 26
Slide: Compare at equal recall
Run: python 06_compare_at_equal_recall.py
"""
# Note: this is a fragment from the slide. It uses names set up in the files before it (K, TARGET, exact_top_k, np, ...),
# so its functions stop with NameError when you call them on their own.
def fair_compare(configs, xb, queries):
    exact = exact_top_k(xb, queries, K)
    for name, search, knobs in configs:
        for knob in knobs:
            res = [search(q, K, knob)
                   for q in queries]
            ids, lat = zip(*res)
            rec = recall_at_k(ids, exact, K)
            if rec >= TARGET:
                p95 = np.percentile(lat, 95)
                print(name, knob, rec, p95)
                break

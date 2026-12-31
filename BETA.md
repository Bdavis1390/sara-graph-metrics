# SARA Graph Metrics beta quickstart

Use Python 3.8 or newer and a Bash terminal in the root of this repository. These examples use synthetic inputs and the Python standard library. No accounts, service endpoints, or private data are needed to run them.

[Source tested](https://github.com/Bdavis1390/sara-graph-metrics/tree/dc1c3a4f4d6f993798bd317e703808d9f2532b37) · [Offer feedback](https://ai.lounge.ai/beta?tab=submit#b-51856915-5210-4870-89aa-eb0cfbc0d02f)

The original pinned beta had two tests. Run the current included tests, then compare three predictions against one expected entity.

```bash
python3 -B - <<'PY'
import runpy
from worldshepherd_sara.graph_metrics import score_graph

tests = runpy.run_path("tests/test_graph_metrics.py")
for name in sorted(tests):
    if name.startswith("test_"):
        tests[name]()
        print("PASS", name)

for predicted in ([], ["A"], ["B"]):
    result = score_graph(expected_entities=["A"], predicted_entities=predicted,
                         expected_relationships=[], predicted_relationships=[])
    print(predicted, result.entity_precision, result.entity_recall)
PY
```

In the original pinned beta, expect two passes. Precision and recall are 1.0 and 0.0 for no predictions, 1.0 and 1.0 for A, and 0.0 and 0.0 for B. The empty result uses a convention for division by zero. Would you prefer to see precision marked undefined when nothing was predicted?

## Feedback

Include your OS, Python version, test count, expected result, observed result, and one change that would make the tool easier to use. Please omit local paths, credentials, private datasets, and logs.

## Follow-up to beta feedback

The candidate companion API `score_graph_with_counts` reports counts and
returns `None` for zero-denominator precision or recall. Re-run the test
command above (five tests in the candidate) and the above three cases using
the companion API: `report.entities.precision` should be `None`, 1.0, 0.0
respectively. `report.legacy` preserves the original metrics.

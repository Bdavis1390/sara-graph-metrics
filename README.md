# Sara Graph Metrics

[Try the beta examples and share feedback](BETA.md)

Compare expected and predicted graph labels. The utility reports precision
and recall for entities and relationships, plus extra and missing labels.
It compares supplied labels as sets; it does not infer relationships or
verify whether a label is true. It uses only the Python standard library.

From this directory, run the included tests without installing packages:

```sh
python3 -B - <<'PYTEST'
import runpy
tests = runpy.run_path("tests/test_graph_metrics.py")
for name in sorted(tests):
    if name.startswith("test_"):
        tests[name]()
        print("PASS:", name)
PYTEST
```

Source: `deployments/sara_verified_local_v1/` at Sara_pro commit
`234ef0c7fb4b11ffe3c79095d888afada61118c8`.
The original extraction added only copyright and SPDX license comments. The
companion API below is a later additive change.
This standalone package's license does not apply to the rest of Sara_pro.

## Explicit counts and undefined rates (opt-in)

For dashboard aggregation, use the companion API so an absent denominator
does not look like perfect precision. The original `score_graph` result and
zero-denominator convention are unchanged.

```python
from worldshepherd_sara.graph_metrics import score_graph_with_counts

report = score_graph_with_counts(
    expected_entities=["A"], predicted_entities=[],
    expected_relationships=[], predicted_relationships=[],
)
assert report.entities.precision is None
assert report.entities.recall == 0.0
assert report.entities.predicted_count == 0
assert report.entities.expected_count == 1
assert report.legacy.entity_precision == 1.0
```

For multiple cases, sum true positives and the respective denominators before
calculating micro-averaged rates; return undefined if that summed denominator
is zero. Do not treat undefined as zero or one. Counts are for distinct labels,
not multiple occurrences.

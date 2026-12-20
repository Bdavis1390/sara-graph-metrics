# Sara Graph Metrics

[Try the beta examples and share feedback](BETA.md)

Compare expected and predicted graph labels. The utility reports precision
and recall for entities and relationships, plus extra and missing labels.
It compares supplied labels as sets; it does not infer relationships or
verify whether a label is true. It uses only the Python standard library.

From this directory, run the two included tests without installing packages:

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
Only the copyright and SPDX license comments were added to the Python files.
This standalone package's license does not apply to the rest of Sara_pro.

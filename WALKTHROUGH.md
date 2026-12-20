# Databricks runtime upgrade: the two-row challenge

Two staging runs each produced two rows. If you only checked the row count, both would pass. What would you check before approving the upgrade?

| Order ID | Baseline amount | Candidate amount |
| --- | ---: | ---: |
| A-101 | 120.00 | 120.00 |
| A-102 | 80.00 | 79.25 |
| **Total** | **200.00** | **199.25** |

<details>
<summary>Reveal what the comparator flags</summary>

Order **A-102** is lower by **0.75**. The row count and order IDs match, but the keyed comparison fails. This is deliberately changed teaching data, not a measured Databricks defect. The full output is in <a href="regression-kit/expected.json">expected.json</a>.

</details>

## Reproduce it on your computer

[Download the v0.1.0 ZIP](https://raw.githubusercontent.com/sahithya9550/ShiftPilot-Community/e980332685c0fa77157f234730d8ef3e9fff65d4/downloads/shiftpilot-regression-kit-v0.1.0.zip), unzip it, and open a terminal in the extracted kit directory. With Python 3:

~~~sh
python compare.py fixtures/baseline.csv fixtures/candidate.csv
~~~

If your machine uses `python3`, use that in place of `python`. You should see `"status": "FAIL"`, the changed order, and a delta of `"-0.75"`. Exit code **1** is expected for this fixture: the script is reporting a difference, not crashing. To see a passing check, compare `fixtures/baseline.csv` to itself.

Prefer a notebook? Open [regression.ipynb](regression-kit/regression.ipynb) in Databricks or Jupyter and run both code cells. The notebook carries its own synthetic inputs and does not launch an upgrade.

## Take this to staging

1. Run the same job and the same frozen input snapshot on the old and candidate runtimes.
2. Compare outputs by a stable key, then reconcile totals separately. Equal totals can also hide changes that cancel each other out.
3. Add expected tolerances, schema checks, and rollback criteria from the [staging checklist](regression-kit/CHECKLIST.md). Use Spark for large comparisons; the CLI is for small, sanitized extracts.

The output comparison and the [browser dependency analyzer](https://shiftpilot-ai-fsaa.onrender.com/analyze.html) answer different questions. One catches output changes; the other flags risks from declared library tags. Neither certifies upgrade safety.

**What check would you add?** [Suggest a staging check](https://github.com/sahithya9550/ShiftPilot-Community/issues/new?template=feature.yml) using only synthetic data. Please don’t post production records, job configurations, or credentials.

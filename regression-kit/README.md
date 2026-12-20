# Databricks Upgrade Regression Kit

**Same row count. Different totals.** Each synthetic run contains two orders. The total drops from **200.00** to **199.25**, and order **A-102** is the difference. The candidate change is intentionally injected; it is not a claimed Databricks defect.

[Download kit v0.1.0](https://raw.githubusercontent.com/sahithya9550/ShiftPilot-Community/main/downloads/shiftpilot-regression-kit-v0.1.0.zip) · [Notebook](regression.ipynb) · [Staging checklist](CHECKLIST.md)

## Run it

- **Databricks or Jupyter:** Import `regression.ipynb` into a Python notebook and run both code cells. It includes the synthetic inputs, needs no external packages or connected data, and asserts the intended result. The notebook compares row-level results; it does not provision clusters or run a Databricks upgrade for you.
- **Local Python:** From the extracted kit directory, run:

~~~sh
python compare.py fixtures/baseline.csv fixtures/candidate.csv
python -m unittest -v
~~~

The comparator returns **1** for a detected difference (expected here), **0** for matching extracts, and **2** for bad inputs. The exact result is in [expected.json](expected.json). The tests also show how two totals can match despite changed amounts on individual orders.

## Use your own staging extracts

Supply two CSVs with the exact header `order_id,amount`, unique nonblank IDs and amounts with at most two decimals in the same currency. Use small, sanitized extracts; this exact-cent comparator does not apply tolerances, evaluate schemas or certify production readiness. It makes no network calls. Never upload actual customer data to GitHub.

The files under `regression-kit/` and the kit download are licensed under [Apache 2.0](LICENSE). This does not change the license or visibility of any other ShiftPilot code.

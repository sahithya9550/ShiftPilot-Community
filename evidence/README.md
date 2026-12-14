# Spark upgrade experiments

We ran the same Python script on local Apache Spark 3.5.5 and 4.0.1 with Python 3.12, Java 21 and two local workers. Each experiment generates 100,000 rows. These are synthetic, reproducible checks, not customer deployments or managed Databricks benchmarks.

| Measurement | [Spark 3.5.5](3.5.5.json) | [Spark 4.0.1](4.0.1.json) |
| --- | --- | --- |
| Default ANSI setting observed | false | true |
| CAST to integer | 99,900 valid | CAST_INVALID_INPUT |
| TRY_CAST to integer | 99,900 valid | 99,900 valid |
| Sum after TRY_CAST | 4,950,000 | 4,950,000 |
| Baseline groups | 50 | 50 |
| Deliberately changed groups | 1 | 1 |
| Injected total difference | 100 cents | 100 cents |

## 1. Malformed values after an upgrade

Every thousandth value is the string "invalid". With the observed defaults, the older engine returns null for the 100 malformed values. The newer engine raises an error. TRY_CAST returns null for the same 100 inputs on both engines. Keep a separate reject count and decide with the data owner whether nulls are acceptable. Never substitute a silent conversion for a required validation rule.

## 2. Same row count, different revenue

Group by ID modulo 50 and sum integer cents. The baseline hashes match across versions. Then inject a one-cent increase for IDs divisible by 1,000. All 100 affected IDs map to the same group. Comparing counts alone misses the entire difference. A keyed comparison detects one changed group and a $1 increase. The change was deliberate, not a Spark defect.

## Reproduce

Use a clean directory, a compatible JDK and Python 3.12. From this evidence directory on macOS or Linux run

```bash
for v in 3.5.5 4.0.1
do
  python3 -m venv ".venv-$v"
  ".venv-$v/bin/python" -m pip install "pyspark==$v"
  SPARK_LOCAL_IP=127.0.0.1 ".venv-$v/bin/python" verify.py > "repeat-$v.json"
  diff -u "$v.json" "repeat-$v.json"
done
```

The expected cast error may appear on stderr. The script catches that specific failure and validates the numeric results. No workspace or customer data is required.

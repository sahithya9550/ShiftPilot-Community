# Databricks Runtime upgrade: staging checklist

- Freeze one representative, sanitized input snapshot. Run the same job twice, changing only the target runtime. Capture job revision, runtime, interpreter, SQL settings and dependency versions for both.
- Match schemas, key uniqueness, null counts and rejection counts. Reconcile row counts, stable-key differences and financial aggregates separately; equal totals can hide offsetting row-level errors.
- Check joins, type casts, time zones, decimal scale and error paths. Run larger comparisons in Spark on the cluster; this kit handles small CSV extracts only.
- Investigate every unexplained difference. Agree on field-specific tolerances up front where exact equality is inappropriate. Record who reviewed the results and how to roll back.
- Keep production records, internal IDs, and environment details out of GitHub issues and discussions. Share only synthetic reproductions.

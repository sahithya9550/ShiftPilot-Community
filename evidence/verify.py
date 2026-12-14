"""Repeat with clean PySpark 3.5.5 and 4.0.1 environments. No network data."""
import hashlib
import json
from pyspark.sql import SparkSession

spark = (SparkSession.builder.master("local[2]").appName("ShiftPilot verification")
         .config("spark.ui.enabled", "false").config("spark.sql.shuffle.partitions", "4")
         .getOrCreate())
spark.sparkContext.setLogLevel("OFF")
result = {"engine": spark.version, "ansi": spark.conf.get("spark.sql.ansi.enabled")}
try:
    spark.sql("""SELECT id, CASE WHEN id % 1000 = 0 THEN 'invalid'
      ELSE CAST(id % 100 AS STRING) END AS raw_value FROM range(100000)""").createOrReplaceTempView("raw")
    def totals(fn):
        return spark.sql(f"""SELECT count(*) AS rows, count(amount) AS valid, sum(amount) AS total
          FROM (SELECT {fn}(raw_value AS INT) AS amount FROM raw)""").first().asDict()
    try:
        result["cast"] = totals("cast")
    except Exception as exc:
        if "CAST_INVALID_INPUT" not in str(exc):
            raise
        result["cast"] = "CAST_INVALID_INPUT"
    result["try_cast"] = totals("try_cast")
    assert result["try_cast"] == {"rows": 100000, "valid": 99900, "total": 4950000}
    assert result["cast"] == ("CAST_INVALID_INPUT" if result["ansi"]=="true" else result["try_cast"])
    def groups(fee):
        return [list(row) for row in spark.sql(f"""SELECT id % 50 AS bucket,
            sum(100 + id % 31 + CASE WHEN id % 1000 = 0 THEN {fee} ELSE 0 END) AS cents
            FROM range(100000) GROUP BY 1 ORDER BY 1""").collect()]
    baseline, altered = groups(0), groups(1)
    result["groups"] = len(baseline)
    result["altered_groups"] = len(altered)
    result["changed_groups"] = sum(a != b for a,b in zip(baseline, altered))
    result["delta_cents"] = sum(b[1] - a[1] for a,b in zip(baseline,altered))
    result["groups_sha256"] = hashlib.sha256(json.dumps(baseline,separators=(',',':')).encode()).hexdigest()
    assert (result["groups"], result["altered_groups"], result["changed_groups"], result["delta_cents"]) == (50,50,1,100)
    print(json.dumps(result,indent=2))
finally:
    spark.stop()

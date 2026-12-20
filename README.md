<div align="center">

# ShiftPilot AI

**Check a Databricks job in your browser before you change the runtime.**

[**Analyze a job**](https://shiftpilot-ai-fsaa.onrender.com/analyze.html) · [Interactive demo](https://shiftpilot-ai-fsaa.onrender.com/) · [Spark experiments](evidence/README.md) · [Open an issue](https://github.com/sahithya9550/ShiftPilot-Community/issues/new/choose)

</div>

## Same row count. Different totals.

**Download and run a reproducible upgrade check.** Two synthetic extracts both have two rows, but the candidate drops from 200.00 to 199.25. The kit finds the changed order by ID. The difference is injected for teaching, not a claimed Databricks defect.

[Download the kit (ZIP)](https://raw.githubusercontent.com/sahithya9550/ShiftPilot-Community/main/downloads/shiftpilot-regression-kit-v0.1.0.zip) · [Open the Databricks/Jupyter notebook](regression-kit/regression.ipynb) · [Read the staging checklist](regression-kit/CHECKLIST.md)

## Start with a sample

1. Open the [free analyzer](https://shiftpilot-ai-fsaa.onrender.com/analyze.html). Choose **Load example** and **Compare upgrades**.
2. Compare the two 16.4 LTS cards. The Python wheel targets CPython 3.10. Switching from Scala 2.12 to 2.13 adds a second conflict.
3. Select a target and download its findings. Use the [upgrade checklist](https://github.com/sahithya9550/sahithya9550/tree/main/ShiftPilot) to plan staging tests.

For your own analysis, use a sanitized JSON export, up to 2 MB. The analyzer runs locally in your tab and has no upload endpoint. It reads declared runtime and library tags. It cannot test a real cluster, inspect package contents or certify compatibility. Keep credentials out of inputs and review artifact labels before sharing a report.

## Why check the outputs too?

In our [local Spark experiments](evidence/README.md), both engines processed the same synthetic input of 100,000 rows. A deliberately introduced one-cent change in every thousandth row changed a total by $1 while preserving all 50 groups. A separate invalid-cast test produced a real difference between Spark 3.5.5 and 4.0.1. [See the results](https://shiftpilot-ai-fsaa.onrender.com/?view=studies).

## Get involved

- **Star this repository** to bookmark ShiftPilot. Use Watch for GitHub notifications.
- [Request a feature](https://github.com/sahithya9550/ShiftPilot-Community/issues/new?template=feature.yml) or [report a bug](https://github.com/sahithya9550/ShiftPilot-Community/issues/new?template=bug.yml). Use synthetic examples only. Never post private configurations or logs.
- [Request early access by email](mailto:sahithya.mannu@gmail.com?subject=ShiftPilot%20Early%20Access&body=Please%20add%20me%20to%20the%20ShiftPilot%20early%20access%20list.). Send the draft to register interest. We use the sender address for early-access updates. Reply to request removal.

This is the public community and evidence repository. The application backend and team workspace remain private. ShiftPilot is independent of Databricks.

© 2026 Sahithya Mannaru. All rights reserved. See [terms](LICENSE).

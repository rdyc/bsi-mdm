# Fix log

Hand-written. `run_all.py` does not touch this file. One row per finding you work on.

How to use it: see "Working on the findings" in `README.md`.

- Name the finding by its **title** and the **object**. Do not use `F-nn`: the numbers change whenever a finding is added or removed.
- Do not write passwords, tokens or connection strings here.
- *Status*: `Open`, `In progress`, `Fixed in Developer`, `Verified` (confirmed after a new export or a test load), `Not a defect` (add the reason), `Won't fix` (add the reason).

| Finding (title) | Object(s) | Owner | Status | Date | Export checked | Notes / evidence |
|---|---|---|---|---|---|---|
| Example: SQL override column order differs from source port order | m_NOS_CLASSIC_GADAI / Read_REPL_NOS_CLASSIC_GADAI1 | (name) | Open | YYYY-MM-DD | (file name of the export) | Swap the two select-list columns, or the port order. Check after the next export. |

## Notes on a finding that is not a defect

If you decide a finding is a false positive, write the evidence here (what you checked in the raw XML or in the database). If the rule is wrong, change it in `tools/findings.py` and add the case to "Lessons: false positives already ruled out" in `AGENTS.md`.

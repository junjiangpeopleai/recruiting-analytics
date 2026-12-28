# Validation record

All observations below refer to the historical session preserved in the conversation, not execution of this recovery package.

| Check | Historical observation | Scope |
| --- | --- | --- |
| Total distinct applications | 1,436 | Cortex Analyst Playground |
| Requisition breakdown | 24 rows; sample counts matched manual query | Partial comparison |
| Total offers / accepted | 46 / 33 | Playground |
| Acceptance percentage | 71.739130 | Arithmetically matches 33 / 46 × 100 |
| Explicit recruiter acceptance ranking | Leo, Maya, Daniel, Priya | Playground |
| Ambiguous "performing best" question | Chose metrics and sorted by application volume | Known clarification failure |
| Department applications | 6 rows, Engineering 440 | Actual Streamlit chart and summary |
| App SQL execution error | Removed `.limit(1000)` wrapper; query then ran | Historical fix |

Recruiter breakdown observed: Maya 492 applications, 16 offers, 12 accepted; Leo 391, 13, 10; Daniel 375, 14, 10; Priya 178, 3, 1. Totals reconcile to 1,436 / 46 / 33. This does not independently prove join correctness.

## Not established
No comprehensive evaluation suite, permissions review, representative user acceptance test, performance benchmark, production deployment review, or measured customer outcome. Source breakdown and time-series prompts were proposed but their results were not confirmed in the available record.

## Revalidation after recovery
1. Confirm original tables, key uniqueness, nulls, and orphan relationships.
2. Inspect the exported final YAML and each metric's denominator and join paths.
3. Run `sql/reference_checks.sql` and compare with natural-language results over the same data snapshot.
4. Test explicit and ambiguous prompts, pending offers, empty data, repeat stage episodes, and multiple applications per candidate.
5. Exercise the deployed app with the intended role and verify chart, data, summary, and SQL agree.
6. Record fresh evidence and update this document with dates and exact outcomes.

## Local recovery checks
Python AST parsing and ZIP integrity are checked when this package is built. These checks do not validate Snowflake APIs, SQL execution, package compatibility, or runtime permissions.

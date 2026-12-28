# Recruiting Insights — Snowflake Analytics Prototype

An AI-assisted portfolio project by Jun Jiang exploring how recruiting teams can ask questions in natural language and inspect database results through a simple application.

**Status:** historically demonstrated prototype; documentation and app source recovered from conversation records. This package has not been revalidated against a live Snowflake account. It is not a complete, one-click deployment.

## Problem and users
Recruiting leaders need answers across applications, requisitions, candidate sources, offers, and recruiting stages. Users should not need to write SQL, but consistent metric definitions and correct joins still matter.

## Demonstrated workflow
A user enters a question in a Streamlit app. The app calls Snowflake Cortex Analyst with a semantic view. Analyst returns SQL; Snowflake executes it; the app displays a table, a categorical bar chart when appropriate, and a simple result-derived summary.

## My contribution and platform capabilities
I selected recruiting use cases, prepared and reviewed demo data with AI assistance, reviewed entity grains and metric meanings, corrected model assumptions, configured and tested the semantic view, and assembled the Streamlit experience using AI-generated code. Snowflake supplies storage, query execution, hosting, and Cortex Analyst's natural-language-to-SQL capability. I did not train a model or independently engineer every component.

## Historical results
| Scenario | Observed result |
| --- | --- |
| Total applications | 1,436 |
| Total offers | 46 |
| Accepted offers | 33 |
| Offer acceptance rate | 71.739130% |
| Applications grouped by department | 6 departments; Engineering highest at 440 |

These are recorded demo outcomes, not fresh test results or business impact measurements. See [validation notes](docs/VALIDATION.md).

## Files
- `streamlit_app.py`: recovered app implementation, with recovery edits documented below.
- `docs/SEMANTIC_DESIGN.md`: entity, relationship, metric, and recovery notes.
- `docs/VALIDATION.md`: historical checks, limitations, and retest checklist.
- `docs/DEMO_SCRIPT.md`: short recording plan and copyable prompts.
- `docs/RECOVERY_AND_SETUP.md`: setup prerequisites and missing assets.
- `sql/reference_checks.sql`: independent read-only queries to rerun once original tables are available.
- `requirements.txt`: unpinned dependency names; not a validated lockfile.

## Recovery edits
The recovered implementation uses `session.sql(sql).to_pandas()`, reflecting the fix that resolved the historical trailing-semicolon wrapping error. It also includes an explicit read-only statement check, a result display cap, numeric normalization, and clear summary labels. These additions were syntax-checked locally, but have not been integration-tested in Snowflake. The statement check is basic defense in depth, not a SQL security parser; deploy using a least-privilege role.

## Missing assets and limitations
The final deployed semantic-view YAML, original CSV data, full table/view setup SQL, deployment manifest, and video are not present in this package. The original auto-generated YAML had known incorrect assumptions, so it is deliberately not presented as the final model. No screenshots or recording are fabricated. A live app requires an authorized Snowflake account and the restored semantic view and data.

The app sends one question at a time (no conversational memory). Charts cover simple category/metric results. Summary text is calculated in Python, not an LLM-written analytical report. Ambiguous performance questions remain a known evaluation gap. Access controls, adversarial prompts, and production readiness have not been comprehensively tested.

## Next step
Recover the original Snowflake objects and export the final YAML. Rerun the documented checks, then capture a short demo and add its link here. Do not publish credentials, session tokens, private account configuration, or real candidate data.

# Recovery and setup

## What this package preserves
The app workflow, recorded outcomes, semantic design decisions, known limitations, and a repeatable demo plan. It is reconstructed from the visible conversation, not downloaded from the final deployed workspace.

## Assets to retrieve
1. Latest `streamlit_app.py` from Snowflake; compare with this recovered version.
2. Final deployed semantic-view YAML for RECRUITING_DEMO.ANALYTICS.RECRUITING_ANALYTICS.
3. Original synthetic CSV files and table/view DDL.
4. Runtime/deployment configuration without secrets.
5. Fresh screenshots and a recording after revalidation.

## Runtime assumptions
The app is intended for Streamlit in Snowflake and uses `st.connection("snowflake").session()`. It is not a standalone local app without connection configuration. The recovered HTTP path uses Snowflake container session credentials when available and falls back to the Snowflake `_snowflake` request helper for the earlier runtime path. Availability must be checked in the chosen environment.

Set the semantic view using `RECRUITING_SEMANTIC_VIEW` in the environment if needed; otherwise the historical fully qualified name is used. Restore the view and data before running queries. Install dependency names from requirements in a compatible Snowflake runtime; versions were not captured.

Use an execution role limited to the required data and AI services. The historical preview used ACCOUNTADMIN; that is a historical detail, not a recommended deployment configuration.

## Upload to GitHub
Create or select a repository named `recruiting-analytics-prototype`. Unzip the package, then upload the contents of its project folder (not only the ZIP). README should appear at the repository root. Review the files and commit. Add the final YAML and demo later once recovered. No GitHub sync or repository creation is performed merely by generating this package.

## Handoff to another coding assistant
"Use README and the recovery notes as the source of truth. Preserve the distinction between historical evidence and current validation. Recover original assets before replacing them. Do not invent screenshots, live tests, sample datasets, or a final semantic YAML and label them as original. Any rebuilt model must be labeled and tested as a new version."

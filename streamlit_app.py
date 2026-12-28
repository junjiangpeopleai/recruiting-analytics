"""Recovered prototype; see README for provenance and unvalidated recovery edits."""
import json
import os
from decimal import Decimal

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Recruiting Insights", page_icon="📊", layout="wide")
SEMANTIC_VIEW = os.environ.get(
    "RECRUITING_SEMANTIC_VIEW", "RECRUITING_DEMO.ANALYTICS.RECRUITING_ANALYTICS"
)
ENDPOINT = "/api/v2/cortex/analyst/message"
DISPLAY_LIMIT = 1000
conn = st.connection("snowflake")
session = conn.session()


def ask_analyst(question):
    body = {
        "messages": [{"role": "user", "content": [{"type": "text", "text": question}]}],
        "semantic_view": SEMANTIC_VIEW,
    }
    if os.path.exists("/snowflake/session/token"):
        import requests
        with open("/snowflake/session/token", encoding="utf-8") as token_file:
            token = token_file.read().strip()
        response = requests.post(
            f"https://{os.environ['SNOWFLAKE_HOST']}{ENDPOINT}",
            headers={
                "Authorization": f"Bearer {token}",
                "X-Snowflake-Authorization-Token-Type": "OAUTH",
                "Content-Type": "application/json",
            },
            json=body,
            timeout=90,
        )
        response.raise_for_status()
        return response.json()
    import _snowflake
    response = _snowflake.send_snow_api_request(
        "POST", ENDPOINT, {}, {}, body, {}, 60000
    )
    content = response["content"]
    payload = json.loads(content) if isinstance(content, str) else content
    if response["status"] >= 400:
        raise RuntimeError(payload.get("message", str(payload)))
    return payload


def prepare_dataframe(df):
    df = df.copy()
    for column in df.columns:
        values = df[column].dropna()
        if not values.empty and values.map(lambda x: isinstance(x, Decimal)).all():
            df[column] = pd.to_numeric(df[column])
    return df


def label(column):
    return column.replace("_", " ").title()


def format_number(value, column=""):
    if pd.isna(value):
        return "Not available"
    if pd.api.types.is_number(value):
        if "PCT" in column.upper():
            return f"{float(value):,.2f}%"
        return f"{float(value):,.0f}" if float(value).is_integer() else f"{float(value):,.2f}"
    return str(value)


def check_statement(sql):
    # A coarse check, not a SQL parser. Database role permissions remain essential.
    if not sql.lstrip().upper().startswith(("SELECT", "WITH")):
        raise ValueError("Expected an analytical SELECT query. Review generated SQL.")
    return sql


def show_result(result):
    df = result["data"]
    st.subheader(result["question"])
    if result["interpretation"]:
        with st.expander("Question interpretation"):
            st.write(result["interpretation"])
    if df.empty:
        st.info("No matching records were found.")
        return
    numeric = list(df.select_dtypes(include="number").columns)
    categories = [c for c in df.columns if c not in numeric]
    if len(df) == 1 and numeric:
        cards = st.columns(min(len(numeric), 4))
        for index, column in enumerate(numeric):
            cards[index % len(cards)].metric(
                label(column), format_number(df.iloc[0][column], column)
            )
    if result["row_count"] > DISPLAY_LIMIT:
        st.warning(f"Showing the first {DISPLAY_LIMIT:,} of {result['row_count']:,} returned rows. Narrow your question for a complete chart.")
    metric = numeric[0] if numeric else None
    category = categories[0] if categories else None
    chart_tab, data_tab = st.tabs(["Chart", "Data"])
    with chart_tab:
        if numeric and categories and len(df) > 1:
            category = st.selectbox("Group by", categories, key="chart_category")
            metric = st.selectbox("Metric", numeric, key="chart_metric")
            chart_data = df[[category, metric]].copy()
            chart_data[category] = chart_data[category].fillna("Not recorded").astype(str)
            if chart_data[category].duplicated().any():
                st.info("Some labels repeat. Ask for one row per category or choose a more specific group.")
            else:
                st.bar_chart(chart_data.set_index(category)[[metric]])
        else:
            st.info("This result is best displayed as a number or table. Ask for a breakdown to create a chart.")
    with data_tab:
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.download_button("Download displayed results", df.to_csv(index=False).encode(),
                           file_name="recruiting_results.csv", mime="text/csv")
    st.subheader("Summary")
    st.caption("Calculated from displayed results; not an AI-written analytical report.")
    if len(df) == 1:
        for column in df.columns:
            st.write(f"**{label(column)}:** {format_number(df.iloc[0][column], column)}")
    else:
        st.write(f"The query returned **{result['row_count']:,} rows**.")
        if metric and category:
            valid = df.dropna(subset=[metric])
            if not valid.empty:
                top = valid.loc[valid[metric].idxmax()]
                st.write(f"The highest displayed **{label(metric)}** is **{format_number(top[metric], metric)}**, for **{top[category]}**.")
        st.write("These results describe the selected metrics and scope; they do not establish causes or overall performance.")
    with st.expander("View generated SQL"):
        st.code(result["sql"], language="sql")


st.title("Recruiting Insights")
st.write("Ask a question. Explore your recruiting data.")
st.caption("Recruiting Analytics Prototype • Requires a connected Snowflake environment")
examples = [
    "Show the number of applications by department across all dates.",
    "Show the number of applications by candidate source across all dates.",
    "Rank recruiters by offer acceptance rate across all dates. Include offer count and accepted offer count.",
    "How many applications are there in total across all dates?",
]
example = st.selectbox("Try an example", examples)
with st.form("question_form"):
    question = st.text_area("Your question", value=example, height=90)
    submitted = st.form_submit_button("Generate insights", type="primary")
if submitted:
    st.session_state.pop("result", None)
    st.session_state.pop("analyst_text", None)
    if not question.strip():
        st.warning("Enter a question first.")
    else:
        try:
            with st.spinner("Analyzing your question and querying data..."):
                response = ask_analyst(question.strip())
                blocks = response.get("message", {}).get("content", [])
                text = "\n\n".join(b.get("text", "") for b in blocks if b.get("type") == "text")
                statements = [b["statement"] for b in blocks if b.get("type") == "sql"]
                if not statements:
                    st.session_state["analyst_text"] = text or "Please rephrase your question."
                else:
                    sql = check_statement(statements[0])
                    # Historical fix: avoid wrapping a semicolon-terminated SQL query in .limit().
                    # Display cap below does not cap database work or fetched rows.
                    df = prepare_dataframe(session.sql(sql).to_pandas())
                    st.session_state["result"] = {
                        "question": question.strip(), "interpretation": text,
                        "sql": sql, "data": df.head(DISPLAY_LIMIT), "row_count": len(df),
                    }
                    st.session_state.pop("chart_category", None)
                    st.session_state.pop("chart_metric", None)
        except Exception as exc:
            st.error("The request could not be completed.")
            with st.expander("Error details", expanded=True):
                st.write(str(exc))
if "analyst_text" in st.session_state:
    st.info(st.session_state["analyst_text"])
if "result" in st.session_state:
    show_result(st.session_state["result"])
else:
    st.info("Choose an example or enter your own question, then select Generate insights.")

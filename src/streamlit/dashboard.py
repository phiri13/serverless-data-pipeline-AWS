import streamlit as st
import boto3
import pandas as pd
from decimal import Decimal

st.set_page_config(page_title="AWS Data Pipeline Dashboard", layout="wide")

st.title("📊 Serverless Data Pipeline Metrics")

# AWS config (uses your local AWS credentials)
dynamodb = boto3.resource("dynamodb", region_name="us-east-1")
table = dynamodb.Table("pipeline-metrics")

@st.cache_data(ttl=60)
def load_metrics():
    response = table.scan()
    items = response.get("Items", [])
    if not items:
        return pd.DataFrame()

    df = pd.DataFrame(items)

    # Convert Decimal to int
    if "rows_processed" in df.columns:
        df["rows_processed"] = df["rows_processed"].apply(
            lambda x: int(x) if isinstance(x, Decimal) else x
        )

    return df

df = load_metrics()

if df.empty:
    st.warning("No pipeline runs found yet.")
    st.stop()

# --- KPIs ---
total_runs = len(df)
success_rate = (df["status"] == "SUCCESS").mean() * 100
total_rows = df["rows_processed"].sum()

col1, col2, col3 = st.columns(3)
col1.metric("Total Pipeline Runs", total_runs)
col2.metric("Success Rate (%)", f"{success_rate:.1f}")
col3.metric("Total Rows Processed", f"{total_rows:,}")

st.divider()

# --- Charts ---
st.subheader("Pipeline Runs Over Time")
df["timestamp"] = pd.to_datetime(df["timestamp"])
runs_over_time = df.sort_values("timestamp")

st.line_chart(runs_over_time.set_index("timestamp")["rows_processed"])

st.subheader("Pipeline Run Details")
st.dataframe(
    df.sort_values("timestamp", ascending=False),
    use_container_width=True
)

"""ShopScope interactive customer-behaviour dashboard.
Run: streamlit run app.py
"""
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parent
CLEAN = ROOT / "data/processed/customer_behavior_clean.csv"
DEMO = ROOT / "data/demo/demo_customer_shopping_behavior.csv"

st.set_page_config(page_title="ShopScope | Customer Insights", page_icon="🛍️", layout="wide")
st.title("🛍️ ShopScope")
st.caption("Retail Customer Behaviour & Shopping Trends | Python • SQL • Streamlit")

@st.cache_data
def load_data():
    path = CLEAN if CLEAN.exists() else DEMO
    data = pd.read_csv(path)
    if "purchase_amount_usd" not in data.columns:
        from src.cleaning import clean_data
        data, _ = clean_data(data)
    return data, path

try:
    df, source_path = load_data()
except Exception as exc:
    st.error(f"Could not load project data: {exc}")
    st.stop()

if "demo" in str(source_path):
    st.warning("DEMO MODE: showing synthetic sample rows. Download the public source dataset with `python download_dataset.py`, then run `python run_pipeline.py` for portfolio analysis.")
else:
    st.success("Official public customer-shopping dataset loaded. Filters below update all charts.")

st.sidebar.header("Dashboard filters")
def filter_values(column):
    return sorted(df[column].dropna().astype(str).unique().tolist())
category_sel = st.sidebar.multiselect("Product category", filter_values("category"), default=filter_values("category"))
season_sel = st.sidebar.multiselect("Season", filter_values("season"), default=filter_values("season"))
gender_sel = st.sidebar.multiselect("Gender", filter_values("gender"), default=filter_values("gender"))
subs_sel = st.sidebar.multiselect("Subscription", filter_values("subscription_status"), default=filter_values("subscription_status"))
age_sel = st.sidebar.multiselect("Age group", filter_values("age_group"), default=filter_values("age_group"))

filtered = df[
    df["category"].astype(str).isin(category_sel)
    & df["season"].astype(str).isin(season_sel)
    & df["gender"].astype(str).isin(gender_sel)
    & df["subscription_status"].astype(str).isin(subs_sel)
    & df["age_group"].astype(str).isin(age_sel)
].copy()

if filtered.empty:
    st.info("No records match the selected filters. Adjust one or more filters in the sidebar.")
    st.stop()

records = len(filtered)
observed_amount = filtered["purchase_amount_usd"].sum()
avg_purchase = filtered["purchase_amount_usd"].mean()
avg_rating = filtered["review_rating"].mean()
discount_share = filtered["has_discount"].mean() if "has_discount" in filtered else filtered["discount_applied"].astype(str).str.lower().eq("yes").mean()

k1,k2,k3,k4,k5 = st.columns(5)
k1.metric("Customer records", f"{records:,}")
k2.metric("Observed amount", f"${observed_amount:,.0f}")
k3.metric("Avg. purchase", f"${avg_purchase:,.2f}")
k4.metric("Avg. rating", f"{avg_rating:.2f} / 5")
k5.metric("Discount share", f"{discount_share:.1%}")
st.caption("Observed purchase amount is the sum of the purchase amounts in the selected customer records; it is not lifetime revenue.")

left, right = st.columns(2)
with left:
    cat = (filtered.groupby("category", as_index=False)
           .agg(observed_amount=("purchase_amount_usd","sum"), records=("customer_id","count"))
           .sort_values("observed_amount", ascending=False))
    st.subheader("Observed purchase amount by category")
    st.plotly_chart(px.bar(cat, x="category", y="observed_amount", color="category", labels={"category":"Category","observed_amount":"Observed amount (USD)"}), use_container_width=True)
with right:
    season = (filtered.groupby("season", as_index=False)
              .agg(avg_purchase=("purchase_amount_usd","mean"), records=("customer_id","count")))
    st.subheader("Average purchase by season")
    st.plotly_chart(px.bar(season, x="season", y="avg_purchase", color="season", labels={"season":"Season","avg_purchase":"Average purchase (USD)"}), use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("Purchase amount by age group")
    age = (filtered.groupby("age_group", as_index=False)
           .agg(avg_purchase=("purchase_amount_usd","mean"), records=("customer_id","count")))
    st.plotly_chart(px.bar(age, x="age_group", y="avg_purchase", color="age_group", labels={"age_group":"Age group","avg_purchase":"Average purchase (USD)"}), use_container_width=True)
with right:
    st.subheader("Payment-method mix")
    pay = filtered["payment_method"].value_counts().rename_axis("payment_method").reset_index(name="records")
    st.plotly_chart(px.pie(pay, names="payment_method", values="records", hole=.48), use_container_width=True)

left,right = st.columns(2)
with left:
    st.subheader("Discount comparison")
    disc = (filtered.groupby("discount_applied", as_index=False)
            .agg(records=("customer_id","count"), avg_purchase=("purchase_amount_usd","mean")))
    st.plotly_chart(px.bar(disc, x="discount_applied", y="avg_purchase", color="discount_applied", labels={"discount_applied":"Discount applied","avg_purchase":"Average purchase (USD)"}), use_container_width=True)
with right:
    st.subheader("Prior-purchase-count segment")
    loyalty = (filtered.groupby("loyalty_proxy", as_index=False)
               .agg(records=("customer_id","count"), avg_purchase=("purchase_amount_usd","mean")))
    st.plotly_chart(px.bar(loyalty, x="loyalty_proxy", y="records", color="loyalty_proxy", labels={"loyalty_proxy":"History proxy","records":"Customer records"}), use_container_width=True)

st.subheader("Filtered data preview")
st.dataframe(filtered.head(100), use_container_width=True, hide_index=True)
col_a,col_b = st.columns(2)
col_a.download_button("Download filtered records (CSV)", filtered.to_csv(index=False).encode("utf-8"), file_name="shopscope_filtered_records.csv", mime="text/csv")
summary = pd.DataFrame({"metric":["customer_records","observed_purchase_amount_usd","average_purchase_amount_usd","average_review_rating","discount_share"],"value":[records,observed_amount,avg_purchase,avg_rating,discount_share]})
col_b.download_button("Download filtered KPI summary (CSV)", summary.to_csv(index=False).encode("utf-8"), file_name="shopscope_kpi_summary.csv", mime="text/csv")

with st.expander("Data interpretation & limitations"):
    st.markdown("""
    - The supplied data is a cross-sectional snapshot with one customer/latest-purchase record per row.
    - It has no transaction date, profit/cost, return, campaign exposure, or click/impression fields.
    - `previous_purchases` is used only to form a simple history proxy; it is not a measured retention rate.
    - Discount differences are descriptive associations, not causal estimates of discount effectiveness.
    - Do not infer time trends, customer lifetime value, profit, or causal marketing lift from this dataset.
    """)

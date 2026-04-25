import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

# ======================
# 📂 Load Data
# ======================
df = pd.read_excel(r"C:\Users\Rana\Downloads\01KP0PMPWV4XWEC82MBX4MZ0YX.xlsx")

# ======================
# 🧹 Preprocessing
# ======================
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.to_period("M").astype(str)

df["ROAS"] = df["Revenue"] / df["Ad_Spend"]
df["CPA"] = df["Ad_Spend"] / df["Conversions"]
df["Profit_Margin"] = df["Profit"] / df["Revenue"]

# ======================
# 📊 TITLE
# ======================
st.title("🚀 Marketing Analytics Dashboard (Advanced)")

# ======================
# 📌 KPIs
# ======================
col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Revenue", round(df["Revenue"].sum(), 2))
col2.metric("💸 Ad Spend", round(df["Ad_Spend"].sum(), 2))
col3.metric("📞 Conversions", int(df["Conversions"].sum()))
col4.metric("📈 Avg ROAS", round(df["ROAS"].mean(), 2))

# ======================
# 🔥 INSIGHTS (Auto)
# ======================
st.subheader("🧠 Key Insights")

best_service = df.groupby("Service_Category")["Revenue"].sum().idxmax()
best_region = df.groupby("Region")["Revenue"].sum().idxmax()
best_channel = df.groupby("Channel")["ROAS"].mean().idxmax()

st.info(f"🏆 Best Service: {best_service}")
st.info(f"🌍 Best Region: {best_region}")
st.success(f"📢 Best Channel (ROAS): {best_channel}")

# ======================
# 🛠 SERVICES
# ======================
st.subheader("🛠 Service Performance")

fig1 = px.bar(df.groupby("Service_Category")[["Revenue","Profit"]].sum().reset_index(),
              x="Service_Category",
              y="Revenue",
              color="Profit",
              text_auto=True)

st.plotly_chart(fig1, use_container_width=True)

# ======================
# 🌍 REGION ANALYSIS
# ======================
st.subheader("🌍 Region Performance (Revenue vs ROAS)")

region_df = df.groupby("Region")[["Revenue","ROAS","CPA"]].mean().reset_index()

fig2 = px.scatter(region_df,
                  x="Revenue",
                  y="ROAS",
                  size="CPA",
                  color="Region",
                  text="Region")

st.plotly_chart(fig2, use_container_width=True)

# ======================
# 📢 CHANNEL ANALYSIS
# ======================
st.subheader("📢 Channel Efficiency")

fig3 = px.bar(df.groupby("Channel")["ROAS"].mean().reset_index(),
              x="Channel",
              y="ROAS",
              text_auto=True)

st.plotly_chart(fig3, use_container_width=True)

# ======================
# 📅 TREND
# ======================
st.subheader("📅 Monthly Revenue Trend")

fig4 = px.line(df.groupby("Month")["Revenue"].sum().reset_index(),
               x="Month",
               y="Revenue",
               markers=True)

st.plotly_chart(fig4, use_container_width=True)
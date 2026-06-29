import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------
# PAGE CONFIG
# ---------------------------
st.set_page_config(page_title="India's Got Latent Dashboard", layout="wide")

st.title("🎬 India's Got Latent - Analytics Dashboard")

# ---------------------------
# LOAD DATA
# ---------------------------
df = pd.read_csv("final_processed.csv")

# Basic safety checks
if "Engagement" not in df.columns:
    df["Engagement"] = df["Likes"] + df["Reply_Count"]

if "Sentiment_Score" not in df.columns:
    st.error("Sentiment_Score column missing in dataset")
    st.stop()

# ---------------------------
# SIDEBAR NAVIGATION
# ---------------------------
mode = st.sidebar.radio(
    "Select Dashboard View",
    ["Influencer Analysis" , "Act Analysis" ]
)

# =========================================================
# 🎭 ACT DASHBOARD
# =========================================================
if mode == "Act Analysis":

    st.header("🎭 Act Performance Dashboard")

    df_act = df[df["Act_Character"] != "other"].copy()

    # ---------------- Metrics ----------------
    st.subheader("📊 Key Metrics")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Comments", len(df_act))
    col2.metric("Avg Engagement", round(df_act["Engagement"].mean(), 2))
    col3.metric("Avg Sentiment", round(df_act["Sentiment_Score"].mean(), 2))

    # ---------------- Engagement ----------------
    st.subheader("🔥 Engagement by Act")

    act_eng = df_act.groupby("Act_Character")["Engagement"].sum()

    st.bar_chart(act_eng)

    # ---------------- Sentiment ----------------
    st.subheader("😊 Sentiment per Act")

    act_sent = df_act.groupby("Act_Character")["Sentiment_Score"].mean()

    st.bar_chart(act_sent)

    # ---------------- Top Comments ----------------
    st.subheader("💬 Top Engaging Comments (Acts)")

    st.dataframe(
        df_act.sort_values("Engagement", ascending=False)[
            ["Act_Character", "Clean_Comment", "Likes", "Engagement", "Sentiment"]
        ].head(10)
    )

# =========================================================
# 🌟 INFLUENCER DASHBOARD
# =========================================================
elif mode == "Influencer Analysis":

    st.header("🌟 Influencer Performance Dashboard")

    df_inf = df[df["Influencer"] != "unknown"].copy()

    # ---------------- Metrics ----------------
    st.subheader("📊 Key Metrics")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Comments", len(df_inf))
    col2.metric("Avg Engagement", round(df_inf["Engagement"].mean(), 2))
    col3.metric("Avg Sentiment", round(df_inf["Sentiment_Score"].mean(), 2))

    # ---------------- Engagement ----------------
    st.subheader("🔥 Engagement by Influencer")

    inf_eng = df_inf.groupby("Influencer")["Engagement"].sum()

    st.bar_chart(inf_eng)

    # ---------------- Sentiment ----------------
    st.subheader("😊 Sentiment per Influencer")

    inf_sent = df_inf.groupby("Influencer")["Sentiment_Score"].mean()

    st.bar_chart(inf_sent)

    # ---------------- Top Comments ----------------
    st.subheader("💬 Top Engaging Comments (Influencers)")

    st.dataframe(
        df_inf.sort_values("Engagement", ascending=False)[
            ["Influencer", "Clean_Comment", "Likes", "Engagement", "Sentiment"]
        ].head(10)
    )

# ---------------------------
# FOOTER
# ---------------------------
st.markdown("---")
st.markdown("🚀 Built for YouTube Analytics | Act + Influencer Intelligence Dashboard")
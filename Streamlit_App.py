import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import date

# =====================
# PAGE CONFIG (MUST BE FIRST)
# =====================
st.set_page_config(
    page_title="Nigerian Incidence Dashboard",
    layout="wide"
)

# =====================
# LOAD DATA
# =====================
df = pd.read_csv("Faith.csv")

# Convert dates
df["Start date"] = pd.to_datetime(df["Start date"])
df["End date"] = pd.to_datetime(df["End date"])

# =====================
# SIDEBAR
# =====================
st.sidebar.title("User profile")
st.sidebar.write("Owolabi faith oluwanifemi")
st.sidebar.write("Data analyst")

st.sidebar.header("Filters")

# Correct date range from dataset
min_date = df["Start date"].min().date()
max_date = df["Start date"].max().date()

selected_states = st.sidebar.multiselect(
    "Select State(s)",
    options=sorted(df["State"].dropna().unique())
)

start_date = st.sidebar.date_input("Start Date", value=min_date)
end_date = st.sidebar.date_input("End Date", value=max_date)

# =====================
# APPLY FILTERS (THIS IS THE KEY FIX)
# =====================
filtered_df = df.copy()

if selected_states:
    filtered_df = filtered_df[filtered_df["State"].isin(selected_states)]

filtered_df = filtered_df[
    (filtered_df["Start date"] >= pd.to_datetime(start_date)) &
    (filtered_df["Start date"] <= pd.to_datetime(end_date))
]

# Stop if empty
if filtered_df.empty:
    st.warning("No data available for selected filters.")
    st.stop()

# =====================
# TITLE
# =====================
st.title("Nigeria Incidents Dashboard")
st.markdown("### Professional Analytics Dashboard")

# =====================
# KPI SECTION
# =====================
col1, col2, col3 = st.columns(3)

total_incidents = filtered_df.shape[0]
total_deaths = filtered_df["Number of deaths"].sum()
avg_deaths = filtered_df["Number of deaths"].mean()

with col1:
    st.metric("Total Incidents", int(total_incidents))

with col2:
    st.metric("Total Deaths", int(total_deaths))

with col3:
    st.metric("Average Deaths", round(avg_deaths, 2))

# =====================
# CHARTS (ALL USE filtered_df)
# =====================

# 1. Total deaths per state
st.subheader("1. Total deaths per state")
fig, ax = plt.subplots()
filtered_df.groupby("State")["Number of deaths"].sum().sort_values(ascending=False).head(10).plot(kind="bar", ax=ax)
st.pyplot(fig)
st.markdown(" Insights :" 
" Overall, the chart highlights regional disparities, with some states consistently reporting heavy losses while others remain comparatively stable.")


# 2. State with highest deaths
st.subheader("2. State with highest deaths")
fig, ax = plt.subplots()
filtered_df.groupby("State")["Number of deaths"].sum().sort_values(ascending=False).head(5).plot(kind="bar", ax=ax)
st.pyplot(fig)
st.markdown (" INSIGHTS:"
"Oyo is the major hotspot in this group, while Gombe is the least affected.")


# 3. Trend of deaths over time
st.subheader("3. Trend of deaths over time")
fig, ax = plt.subplots()
filtered_df.groupby(filtered_df["Start date"].dt.to_period("M"))["Number of deaths"].sum().plot(ax=ax)
st.pyplot(fig)
st.markdown (" INSIGHTS:"
"A steady drop back below 250 indicates the effect tapered off, possibly due to interventions, natural cycles, or diminishing drivers.")


# 4. Incidents per month
st.subheader("4. Incidents per month")
fig, ax = plt.subplots()
filtered_df["Start date"].dt.month.value_counts().sort_index().plot(kind="bar", ax=ax)
st.pyplot(fig)
st.markdown (" INSIGHTS:"
"The overall pattern suggests stability with small ups and downs rather than sharp spikes or collapses.")



# 5. Incidents per state
st.subheader("5. Incidents per state")
fig, ax = plt.subplots()
filtered_df["State"].value_counts().head(10).plot(kind="bar", ax=ax)
st.pyplot(fig)
st.markdown (" INSIGHTS:"
"It stands out with the highest value, above 600, significantly ahead of the others.")


# 6. Deaths by year
st.subheader("6. Deaths by year")
fig, ax = plt.subplots()
filtered_df.groupby(filtered_df["Start date"].dt.year)["Number of deaths"].sum().plot(ax=ax)
st.pyplot(fig)
st.markdown (" INSIGHTS:"
"A dramatic drop to near 3,000 signals a major shift, possibly due to external changes, interventions, or exhaustion of the driving factor.")


# 7. Incidents per quarter
st.subheader("7. Incidents per quarter")
fig, ax = plt.subplots()
filtered_df.groupby(filtered_df["Start date"].dt.to_period("Q"))["Incident"].count().plot(ax=ax)
st.pyplot(fig)
st.markdown (" INSIGHTS:"
"The trend hovered high between 600_700, showing sustained strength.")


# 8. States with >100 deaths
st.subheader("8. States with >100 deaths")
fig, ax = plt.subplots()
filtered_df.groupby("State")["Number of deaths"].sum().loc[lambda x: x > 100].plot(kind="bar", ax=ax)
st.pyplot(fig)
st.markdown (" INSIGHTS:"
"While a few states cluster in the mid‑range, the majority fall significantly below Borno, suggesting concentrated strength or activity in one region.")


# 9. Cumulative deaths
st.subheader("9. Cumulative deaths over time")
fig, ax = plt.subplots()
filtered_df.sort_values("Start date").set_index("Start date")["Number of deaths"].cumsum().plot(ax=ax)
st.pyplot(fig)
st.markdown (" INSIGHTS:"
"Mortality increased at a steady pace, suggesting persistent underlying factors driving deaths during this period.")


import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Revenue Dashboard", layout="wide")

# ---------------- LOGIN ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

def login():
    st.title("🔐 Login")
    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")

    if st.button("Login"):
        if user == "admin" and pwd == "1234":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Wrong credentials")

if not st.session_state.logged_in:
    login()
    st.stop()

# ---------------- DASHBOARD START ----------------
st.title("📊 Revenue Monitoring Dashboard")

# Sidebar Status Filter
st.sidebar.header("Filter by Status")
selected_status = st.sidebar.selectbox(
    "Select Status",
    ["All", "Approved", "Pending", "Rejected"]
)

# Load Data
df = pd.read_csv("mutation_data.csv")

# ---------------- ADVANCED FILTERS (MAIN PAGE) ----------------
st.subheader("🔎 Search by Area")

col1, col2 = st.columns(2)

# Create list with "All" option
district_list = ["All"] + sorted(df["district"].unique().tolist())
block_list = ["All"] + sorted(df["block"].unique().tolist())
halka_list = ["All"] + sorted(df["halka"].unique().tolist())
mauja_list = ["All"] + sorted(df["mauja"].unique().tolist())

with col1:
    selected_district = st.selectbox("Select District", district_list)
    selected_block = st.selectbox("Select Block", block_list)

with col2:
    selected_halka = st.selectbox("Select Halka", halka_list)
    selected_mauja = st.selectbox("Select Mauja", mauja_list)


name_search = st.text_input("Search Person Name")

# ---------------- FILTER LOGIC ----------------
filtered_df = df.copy()

if selected_district != "All":
    filtered_df = filtered_df[filtered_df["district"] == selected_district]

if selected_block != "All":
    filtered_df = filtered_df[filtered_df["block"] == selected_block]

if selected_halka != "All":
    filtered_df = filtered_df[filtered_df["halka"] == selected_halka]

if selected_mauja != "All":
    filtered_df = filtered_df[filtered_df["mauja"] == selected_mauja]
   

if name_search:
    filtered_df = filtered_df[
        filtered_df["person_name"].str.contains(name_search, case=False)
    ]

if selected_status != "All":
    filtered_df = filtered_df[
        filtered_df["status"] == selected_status
    ]

filtered_df = filtered_df.copy()

# Calculate Pending Days
filtered_df["application_date"] = pd.to_datetime(filtered_df["application_date"])
today = pd.to_datetime("today")
filtered_df["pending_days"] = (today - filtered_df["application_date"]).dt.days

# ---------------- TABLE ----------------
st.subheader("📁 Filtered Records")
st.dataframe(filtered_df)

# ---------------- GRAPH ----------------

# st.subheader("📊 Status Overview")

# if filtered_df.empty:
#     st.warning("No records found for selected filter.")
# else:
#     status_count = filtered_df["status"].value_counts()

#     fig, ax = plt.subplots()
#     status_count.plot(kind="bar", ax=ax)
#     st.pyplot(fig)

# ---------------- PROFESSIONAL STATUS GRAPH ----------------
st.subheader("📊 Application Status Overview")

if filtered_df.empty:
    st.warning("No records found for selected filter.")
else:
    status_order = ["Approved", "Pending", "Rejected"]
    status_count = (
        filtered_df["status"]
        .value_counts()
        .reindex(status_order)
        .fillna(0)
        .astype(int)
    )

    # Create centered layout (not full width)
    left_space, center_graph, right_space = st.columns([1, 2, 1])

    with center_graph:
        fig, ax = plt.subplots(figsize=(6, 4))

        colors = {
            "Approved": "#FF9800",   # Orange
            "Pending": "#4CAF50",    # Green
            "Rejected": "#F44336"    # Red
        }

        bar_colors = [colors.get(status, "#999999") for status in status_count.index]

        bars = ax.bar(status_count.index, status_count.values, color=bar_colors)

        # Add values on top of bars
        for bar in bars:
            height = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height,
                int(height),
                ha='center',
                va='bottom',
                fontsize=10,
                fontweight='bold'
            )

        ax.set_xlabel("")
        ax.set_ylabel("Number of Applications")
        ax.set_title("Status Distribution", fontsize=12, fontweight='bold')

        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)

        st.pyplot(fig)

# ---------------- OFFICER ANALYSIS ----------------
st.subheader("👨‍💼 Officer Pending Analysis")

pending_cases = filtered_df[filtered_df["status"] == "Pending"]

if pending_cases.empty:
    st.info("No pending cases for selected filter.")
else:
    officer_analysis = pending_cases.groupby("officer_name")["pending_days"].mean()
    st.bar_chart(officer_analysis)


# ---------------- AUTO ALERT ----------------
st.subheader("🚨 Auto Alert")

alerts = filtered_df[
    (filtered_df["status"] == "Pending") &
    (filtered_df["pending_days"] > 15)
]

if not alerts.empty:
    st.error(f"{len(alerts)} cases pending more than 15 days")
    st.dataframe(alerts)
else:
    st.success("No long pending cases")

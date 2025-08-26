import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
import os

# Load CSV
file_path = "UberDataset.csv"
df = pd.read_csv(file_path)
df["PURPOSE"] = df["PURPOSE"].replace({
    "Errand": "Errand/Supplies"
})

# Normalize column names
df.columns = [col.strip().title().replace("_", " ") for col in df.columns]

# Fix category text issues
if "Category" in df.columns:
    df["Category"] = df["Category"].astype(str).str.strip().str.title()

# Required columns
required_columns = ["Start Date", "Category", "Miles", "Purpose"]
missing_cols = [col for col in required_columns if col not in df.columns]

if missing_cols:
    st.error(f"❌ Missing columns in the dataset: {missing_cols}")
    st.stop()

# Drop rows with missing values
df = df.dropna(subset=required_columns)

# Convert Start Date to datetime
df["Start Date"] = pd.to_datetime(df["Start Date"], errors='coerce')
df = df.dropna(subset=["Start Date"])

# Extract time-based features
df["Hour"] = df["Start Date"].dt.hour
df["DayOfWeek"] = df["Start Date"].dt.day_name()
df["Month"] = df["Start Date"].dt.month_name()

# Calculate Fare (example: $3 per mile)
df["Fare"] = df["Miles"] * 3

# Create output folder
os.makedirs("outputs", exist_ok=True)

# --- Sidebar menu ---
st.sidebar.title("📊 Uber Ride Data Analysis")
menu = st.sidebar.radio(
    "Select an option:",
    [
        "Number of rides by Category",
        "Total fare by Purpose",
        "Number of rides by Day of Week",
        "Number of rides by Month",
        "Number of rides by Hour",
        "Predict average ride cost",
    ]
)

# --- Plotting functions ---
def plot_rides_by_category():
    fig, ax = plt.subplots()
    category_counts = df["Category"].value_counts()

    if category_counts.empty:
        st.warning("⚠️ No category data available in the dataset.")
        return

    category_counts.plot(kind="bar", color="skyblue", ax=ax)
    ax.set_title("Number of Rides by Category")
    ax.set_xlabel("Category")
    ax.set_ylabel("Number of Rides")
    st.pyplot(fig)

    # Show exact counts as a table
    st.subheader("📋 Category Ride Counts")
    st.write(category_counts)


def plot_fare_by_purpose():
    fig, ax = plt.subplots()
    purpose_fare = df.groupby("Purpose")["Fare"].sum().sort_values()

    if purpose_fare.empty:
        st.warning("⚠️ No purpose data available in the dataset.")
        return

    purpose_fare.plot(kind="barh", color="green", ax=ax)
    ax.set_title("Total Fare by Purpose")
    ax.set_xlabel("Total Fare ($)")
    ax.set_ylabel("Purpose")
    st.pyplot(fig)

    st.subheader("📋 Purpose Fare Totals")
    st.write(purpose_fare)


def plot_rides_by_day():
    fig, ax = plt.subplots()
    order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    day_counts = df["DayOfWeek"].value_counts().reindex(order)

    if day_counts.empty:
        st.warning("⚠️ No day-of-week data available.")
        return

    sns.barplot(x=day_counts.index, y=day_counts.values, palette="pastel", ax=ax)
    ax.set_title("Number of Rides by Day of Week")
    ax.set_ylabel("Number of Rides")
    plt.xticks(rotation=45)
    st.pyplot(fig)

    st.subheader("📋 Day Ride Counts")
    st.write(day_counts)


def plot_rides_by_month():
    fig, ax = plt.subplots()
    month_order = ["January","February","March","April","May","June",
                   "July","August","September","October","November","December"]
    month_counts = df["Month"].value_counts().reindex(month_order).dropna()

    if month_counts.empty:
        st.warning("⚠️ No month data available.")
        return

    month_counts.plot(kind="bar", color="orange", ax=ax)
    ax.set_title("Number of Rides by Month")
    ax.set_ylabel("Number of Rides")
    plt.xticks(rotation=45)
    st.pyplot(fig)

    st.subheader("📋 Month Ride Counts")
    st.write(month_counts)


def plot_rides_by_hour():
    fig, ax = plt.subplots()
    hour_counts = df["Hour"].value_counts().sort_index()

    if hour_counts.empty:
        st.warning("⚠️ No hour data available.")
        return

    hour_counts.plot(kind="line", marker="o", ax=ax)
    ax.set_title("Rides by Hour of Day")
    ax.set_xlabel("Hour")
    ax.set_ylabel("Number of Rides")
    ax.grid(True)
    st.pyplot(fig)

    st.subheader("📋 Hour Ride Counts")
    st.write(hour_counts)


def predict_average_cost():
    st.subheader("🧮 Predict Average Ride Cost")

    # User selects filters
    hour_filter = st.checkbox("Filter by Hour")
    day_filter = st.checkbox("Filter by Day")
    month_filter = st.checkbox("Filter by Month")

    filtered_df = df.copy()

    if hour_filter:
        hour = st.slider("Select Hour (0–23)", 0, 23, 8)
        filtered_df = filtered_df[filtered_df["Hour"] == hour]

    if day_filter:
        day = st.selectbox("Select Day:", 
                           ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"])
        filtered_df = filtered_df[filtered_df["DayOfWeek"] == day]

    if month_filter:
        month = st.selectbox("Select Month:", 
                             ["January","February","March","April","May","June",
                              "July","August","September","October","November","December"])
        filtered_df = filtered_df[filtered_df["Month"] == month]

    # Calculate average fare
    avg = filtered_df["Fare"].mean()
    if pd.isna(avg) or len(filtered_df) == 0:
        st.warning("⚠️ No data for this selection.")
    else:
        st.success(f"Average ride cost = ${avg:.2f} (based on {len(filtered_df)} rides)")

        # Optional: show filtered rides
        with st.expander("🔍 Show filtered rides"):
            st.write(filtered_df[["Start Date", "Category", "Miles", "Fare", "Purpose"]])


# --- Run selected option ---
if menu == "Number of rides by Category":
    plot_rides_by_category()
elif menu == "Total fare by Purpose":
    plot_fare_by_purpose()
elif menu == "Number of rides by Day of Week":
    plot_rides_by_day()
elif menu == "Number of rides by Month":
    plot_rides_by_month()
elif menu == "Number of rides by Hour":
    plot_rides_by_hour()
elif menu == "Predict average ride cost":
    predict_average_cost()

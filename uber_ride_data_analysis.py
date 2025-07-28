import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load CSV
file_path = "UberDataset.csv"  # Make sure the file name and path are correct
df = pd.read_csv(file_path)

# Clean column names
df.columns = [col.strip().title().replace("_", " ") for col in df.columns]

# Check for required columns
required_columns = ["Start Date", "Category", "Miles", "Purpose"]
missing_cols = [col for col in required_columns if col not in df.columns]

if missing_cols:
    print(f"❌ Missing columns in the dataset: {missing_cols}")
    exit()

# Drop rows with missing values in critical fields
df = df.dropna(subset=required_columns)

# Convert Start Date to datetime
df["Start Date"] = pd.to_datetime(df["Start Date"], errors='coerce')
df = df.dropna(subset=["Start Date"])

# Extract time-based features
df["Hour"] = df["Start Date"].dt.hour
df["DayOfWeek"] = df["Start Date"].dt.day_name()
df["Month"] = df["Start Date"].dt.month_name()

# Calculate Fare as $3 per mile
df["Fare"] = df["Miles"] * 3

# Menu display
def show_menu():
    print("\n📊 Uber Ride Data Analysis Options:")
    print("1. Show number of rides by Category")
    print("2. Show total fare by Purpose")
    print("3. Show number of rides by Day of Week")
    print("4. Show number of rides by Month")
    print("5. Show number of rides by Hour")
    print("6. Predict average ride cost for specific Hour/Day/Month")
    print("7. Exit")

# Visualization functions
def plot_rides_by_category():
    category_counts = df["Category"].value_counts()
    category_counts.plot(kind="bar", title="Number of Rides by Category", color="skyblue")
    plt.xlabel("Category")
    plt.ylabel("Number of Rides")
    plt.tight_layout()
    plt.show()

def plot_fare_by_purpose():
    purpose_fare = df.groupby("Purpose")["Fare"].sum().sort_values()
    purpose_fare.plot(kind="barh", title="Total Fare by Purpose", color="green")
    plt.xlabel("Total Fare ($)")
    plt.ylabel("Purpose")
    plt.tight_layout()
    plt.show()

def plot_rides_by_day():
    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    day_counts = df["DayOfWeek"].value_counts().reindex(order)
    sns.barplot(x=day_counts.index, y=day_counts.values, palette="pastel")
    plt.title("Number of Rides by Day of Week")
    plt.xticks(rotation=45)
    plt.ylabel("Number of Rides")
    plt.tight_layout()
    plt.show()

def plot_rides_by_month():
    month_order = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]
    month_counts = df["Month"].value_counts().reindex(month_order).dropna()
    month_counts.plot(kind="bar", title="Number of Rides by Month", color="orange")
    plt.ylabel("Number of Rides")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_rides_by_hour():
    hour_counts = df["Hour"].value_counts().sort_index()
    hour_counts.plot(kind="line", title="Rides by Hour of Day", marker='o')
    plt.xlabel("Hour of Day")
    plt.ylabel("Number of Rides")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

def predict_average_cost():
    print("\n🧮 Predict Average Ride Cost")
    mode = input("Choose filter - hour / day / month: ").strip().lower()

    if mode == "hour":
        try:
            h = int(input("Enter hour (0–23): "))
            avg = df[df["Hour"] == h]["Fare"].mean()
            print(f"Average cost of ride at {h}:00 = ${avg:.2f}" if not pd.isna(avg) else "No data for this hour.")
        except:
            print("Invalid hour.")

    elif mode == "day":
        day = input("Enter day (e.g., Monday): ").strip().title()
        avg = df[df["DayOfWeek"] == day]["Fare"].mean()
        print(f"Average cost of ride on {day} = ${avg:.2f}" if not pd.isna(avg) else "No data for this day.")

    elif mode == "month":
        month = input("Enter month (e.g., January): ").strip().title()
        avg = df[df["Month"] == month]["Fare"].mean()
        print(f"Average cost of ride in {month} = ${avg:.2f}" if not pd.isna(avg) else "No data for this month.")
    else:
        print("Invalid option.")

# Main loop
while True:
    show_menu()
    choice = input("\nEnter your choice (1–7): ").strip()

    if choice == "1":
        plot_rides_by_category()
    elif choice == "2":
        plot_fare_by_purpose()
    elif choice == "3":
        plot_rides_by_day()
    elif choice == "4":
        plot_rides_by_month()
    elif choice == "5":
        plot_rides_by_hour()
    elif choice == "6":
        predict_average_cost()
    elif choice == "7":
        print("Exiting. Goodbye! 👋")
        break
    else:
        print("Invalid choice. Please try again.")

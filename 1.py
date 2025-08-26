import pandas as pd
import random
from datetime import datetime, timedelta
import os

file_path = "UberDataset.csv"  # use your actual filename

# Load dataset if exists, else create new
if os.path.exists(file_path):
    df = pd.read_csv(file_path)
else:
    df = pd.DataFrame(columns=["START_DATE", "END_DATE", "CATEGORY", "START", "STOP", "MILES", "PURPOSE"])

# Number of new rows to generate
n_new = 10000  

# Categories & purposes
categories = ["Business", "Personal", "Family", "Travel", "Shopping"]
purposes = ["Customer Visit", "Temporary Site", "Between Offices"]

# Some sample cities
cities = ["New York", "Boston", "Miami", "Chicago", "Los Angeles", "San Francisco", "Dallas", "Seattle", "Orlando", "Houston"]

# Generate synthetic data
new_data = []
start_date = datetime(2016, 1, 1)

for _ in range(n_new):
    ride_day = start_date + timedelta(days=random.randint(0, 365*2))  # random date within 2 years
    start_time = ride_day + timedelta(minutes=random.randint(0, 1440))  # random time
    end_time = start_time + timedelta(minutes=random.randint(5, 90))   # ride duration 5–90 mins
    
    category = random.choice(categories)
    purpose = random.choice(purposes)
    start_city, stop_city = random.sample(cities, 2)
    miles = round(random.uniform(1, 50), 1)

    new_data.append([
        f"{ride_day.strftime('%m-%d-%Y')} {start_time.strftime('%H:%M')}",  # START_DATE
        f"{ride_day.strftime('%m-%d-%Y')} {end_time.strftime('%H:%M')}",    # END_DATE
        category,   # CATEGORY
        start_city, # START
        stop_city,  # STOP
        miles,      # MILES
        purpose     # PURPOSE
    ])

# Convert to DataFrame with EXACT same columns
df_new = pd.DataFrame(new_data, columns=["START_DATE","END_DATE","CATEGORY","START","STOP","MILES","PURPOSE"])

# Append and save permanently
df = pd.concat([df, df_new], ignore_index=True)
df.to_csv(file_path, index=False)

print(f"✅ Added {n_new} new rows. Dataset now has {len(df)} rows.")

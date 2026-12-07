# Day 67: TravelGrowth synthetic user generation

import pandas as pd
import random

random.seed(42)

NUM_USERS = 100_000

channels = [
    "Organic",
    "Paid Search",
    "Social Media",
    "Referral",
    "Direct"
]

channel_weights = [0.35, 0.30, 0.20, 0.10, 0.05]

acquisition_channels = random.choices(
    channels,
    weights=channel_weights,
    k=NUM_USERS
)

print(acquisition_channels[:10])

channel_series = pd.Series(acquisition_channels)

print(channel_series.value_counts())

user_ids = list(range(1, NUM_USERS + 1))

print(user_ids[:10])
print(len(user_ids))


countries = [
    "United Kingdom",
    "United States",
    "Germany",
    "France",
    "Canada"
]

country_weights = [0.40, 0.25, 0.15, 0.10, 0.10]

user_countries = random.choices(
    countries,
    weights=country_weights,
    k=NUM_USERS
)

print(user_countries[:10])

country_series = pd.Series(user_countries)

print(country_series.value_counts())

signup_calendar = pd.date_range(
    start="2025-01-01",
    end="2025-12-31",
    freq="D"
)

print(signup_calendar[:5])
print(len(signup_calendar))

signup_dates = random.choices(
    signup_calendar,
    k=NUM_USERS
)

print(signup_dates[:5])
print(len(signup_dates))


users_df = pd.DataFrame(
    {
        "user_id": user_ids, 
        "signup_date": signup_dates, 
        "country": user_countries, 
        "acquisition_channel": acquisition_channels
        }
)

print(users_df.head())
print(len(users_df))

print(users_df["user_id"].nunique())
print(users_df.isna().sum())


users_df.to_csv(
    "data/travelgrowth/users.csv",
    index=False
)
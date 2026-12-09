# Day 69: TravelGrowth synthetic session generation

import pandas as pd
import random

random.seed(69)

NUM_SESSIONS = 500_000

users_df = pd.read_csv("data/travelgrowth/users.csv")

print(users_df.head())
print(len(users_df))

session_ids = list(range(1, NUM_SESSIONS + 1))
print(session_ids[:10])
print(len(session_ids))

existing_user_ids = users_df["user_id"].tolist()

print(existing_user_ids[:10])

registered_count = int(NUM_SESSIONS * 0.80)
anonymous_count = NUM_SESSIONS - registered_count

print(registered_count)
print(anonymous_count)

registered_user_ids = random.choices(
    existing_user_ids,
    k=registered_count
)

print(registered_user_ids[:10])
print(len(registered_user_ids))

anonymous_user_ids = [None] * anonymous_count

print(anonymous_user_ids[:10])
print(len(anonymous_user_ids))

session_user_ids = registered_user_ids + anonymous_user_ids

print(len(session_user_ids))

random.shuffle(session_user_ids)

print(session_user_ids[:10])
print(len(session_user_ids))
print(session_user_ids.count(None))


devices = [
    "Mobile",
    "Desktop",
    "Tablet"
]

device_weights = [0.65, 0.30, 0.05]

session_devices = random.choices(
    devices,
    weights=device_weights,
    k=NUM_SESSIONS
)

print(session_devices[:10])

device_series = pd.Series(session_devices)

print(device_series.value_counts())


traffic_sources = [
    "Organic",
    "Paid Search",
    "Direct",
    "Social Media",
    "Referral"
]

traffic_weights = [0.30, 0.25, 0.25, 0.15, 0.05]

session_traffic_sources = random.choices(
    traffic_sources,
    weights=traffic_weights,
    k=NUM_SESSIONS
)

print(session_traffic_sources[:10])

traffic_series = pd.Series(session_traffic_sources)

print(traffic_series.value_counts())


users_df["signup_date"] = pd.to_datetime(
    users_df["signup_date"]
)

signup_lookup = users_df.set_index("user_id")["signup_date"].to_dict()

print(signup_lookup[1])
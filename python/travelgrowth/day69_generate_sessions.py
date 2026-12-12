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


example_signup = signup_lookup[1]

example_session = example_signup + pd.Timedelta(days=5)

print(example_signup)
print(example_session)


simulation_start = pd.Timestamp("2025-01-01")
simulation_end = pd.Timestamp("2025-12-31")

available_days = (simulation_end - example_signup).days

print(available_days)


random_days = random.randint(0, available_days)

random_session = example_signup + pd.Timedelta(days=random_days)

print(random_days)
print(random_session)


session_timestamps = []

for user_id in session_user_ids:

    if user_id is None:
        earliest_date = simulation_start
    else:
        earliest_date = signup_lookup[user_id]

    available_days = (simulation_end - earliest_date).days

    random_days = random.randint(0, available_days)

    session_time = earliest_date + pd.Timedelta(
    days=random_days,
    hours=random.randint(0, 23),
    minutes=random.randint(0, 59),
    seconds=random.randint(0, 59)
    )

    session_timestamps.append(session_time)

print(session_timestamps[:5])
print(len(session_timestamps))


sessions_df = pd.DataFrame({
    "session_id": session_ids,
    "user_id": session_user_ids,
    "session_start": session_timestamps,
    "device_type": session_devices,
    "traffic_source": session_traffic_sources,
    })

sessions_df["user_id"] = sessions_df["user_id"].astype("Int64")
print(sessions_df.head())
print(len(sessions_df))

sessions_df["session_start"] = pd.to_datetime(
    sessions_df["session_start"],
    utc=True
)

print(sessions_df.head(10))
print(sessions_df.dtypes)


other_cols = [c for c in sessions_df.columns if c != "user_id"]

print("Unique session IDs:", sessions_df["session_id"].nunique())
print("Missing user IDs:", sessions_df["user_id"].isna().sum())
print("Missing values in all other columns:\n", sessions_df[other_cols].isna().sum())


validation_df = sessions_df.merge(
    users_df[["user_id", "signup_date"]],
    on = "user_id",
    how = "left",
    validate = "many_to_one",
)

print(validation_df.head(10))
print("Total row count:", len(validation_df))

invalid_user_ids = (
    validation_df["user_id"].notna() &
    validation_df["signup_date"].isna()
)

print("Invalid user references:", invalid_user_ids.sum())

validation_df["signup_date"] = pd.to_datetime(
    validation_df["signup_date"],
    utc=True
)

invalid_chronology = (
    validation_df["user_id"].notna()
    & (validation_df["session_start"] < validation_df["signup_date"])
)

print("Sessions before signup:", invalid_chronology.sum())

valid_start = pd.Timestamp("2025-01-01", tz="UTC")
exclusive_end = pd.Timestamp("2026-01-01", tz="UTC")

outside_period = (
    (sessions_df["session_start"] < valid_start)
    |
    (sessions_df["session_start"] >= exclusive_end)
)

print("Sessions outside simulation:", outside_period.sum())

sessions_df.to_csv(
    "data/travelgrowth/sessions.csv",
    index=False
)
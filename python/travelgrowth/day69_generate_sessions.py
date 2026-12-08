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
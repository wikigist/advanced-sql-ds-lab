import pandas as pd
import random

random.seed(74)

sessions_df = pd.read_csv("data/travelgrowth/sessions.csv")

print(sessions_df.head())
print(len(sessions_df))

search_probability = 0.80

random_number = random.random()

print("Random number:", random_number)

if random_number < search_probability:
    print("Customer performs a search")
else:
    print("Customer does not search")


sessions_df["user_id"] = sessions_df["user_id"].astype("Int64")

sessions_df["session_start"] = pd.to_datetime(
    sessions_df["session_start"],
    utc=True
)

print(sessions_df.dtypes)


random.seed(74)

search_count = 0

for i in range(1000):
    if random.random() < search_probability:
        search_count += 1

print("Customers who searched:", search_count)
print("Customers who did not search:", 1000 - search_count)

print("Actual search rate:", search_count / 1000 * 100)
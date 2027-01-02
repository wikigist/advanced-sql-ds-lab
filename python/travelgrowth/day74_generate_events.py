import pandas as pd
import random
from python.travelgrowth.event_utils import (
    create_event,
    detect_invalid_product_chronology,
    detect_invalid_product_dependencies,
    choose_discovery_path,
    calculate_conversion_rate,
    format_percentage,
    reconcile_session_population,
    count_null_session_ids
    )

random.seed(74)

sessions_df = pd.read_csv("data/travelgrowth/sessions.csv")

print(sessions_df.head())
print(len(sessions_df))

search_probability = 0.80
product_view_probability = 0.60
browse_product_view_probability = 0.30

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


first_session = sessions_df.iloc[0]

print(first_session)


first_event = {
    "event_id": 1,
    "session_id": first_session["session_id"],
    "event_name": "homepage_view",
    "event_time": first_session["session_start"]
}

print(first_event)


events = []

events.append(first_event)

print(events)
print("Total events:", len(events))

second_event = {
    "event_id": 2,
    "session_id": first_session["session_id"],
    "event_name": "search",
    "event_time": first_event["event_time"] + pd.Timedelta(seconds=30)
}

events.append(second_event)

print(events)
print("Total events:", len(events))


events_df = pd.DataFrame(events)

print(events_df)
print(events_df.shape)
print(events_df.dtypes)

random.seed(74)

pilot_size = 100

pilot_events = []

limit = min(pilot_size, len(sessions_df))

for i in range(limit):

    session = sessions_df.iloc[i]

    pilot_events.append(create_event(
        len(pilot_events) + 1,
        session["session_id"],
        "homepage_view",
        session["session_start"]
    ))

    discovery_path = choose_discovery_path(
        random.random()
    )

    if discovery_path == "search":

        pilot_events.append(create_event(
            len(pilot_events) + 1,
            session["session_id"],
            "search",
            session["session_start"] + pd.Timedelta(seconds=30)
        ))

        if random.random() < product_view_probability:

            pilot_events.append(create_event(
                len(pilot_events) + 1,
                session["session_id"],
                "product_view",
                session["session_start"] + pd.Timedelta(seconds=75)
            ))

    elif discovery_path == "browse":

        pilot_events.append(create_event(
            len(pilot_events) + 1,
            session["session_id"],
            "browse",
            session["session_start"] + pd.Timedelta(seconds=30)
        ))

        if random.random() < browse_product_view_probability:

            pilot_events.append(create_event(
                len(pilot_events) + 1,
                session["session_id"],
                "product_view",
                session["session_start"] + pd.Timedelta(seconds=75)
            ))

pilot_events_df = pd.DataFrame(pilot_events)

expected_pilot_sessions_df = sessions_df.iloc[:limit]

null_expected_session_ids = count_null_session_ids(expected_pilot_sessions_df)
null_event_session_ids = count_null_session_ids(pilot_events_df)

print("Null expected session IDs:", null_expected_session_ids)
print("Null event session IDs:", null_event_session_ids)

assert null_expected_session_ids == 0, "Null session IDs in expected sessions"
assert null_event_session_ids == 0, "Null session IDs in generated event"

missing_sessions, unexpected_sessions = reconcile_session_population(
    expected_pilot_sessions_df,
    pilot_events_df
)

print("Missing sessions:", len(missing_sessions))
print("Unexpected sessions:", len(unexpected_sessions))

assert missing_sessions == set(), "Missing pilot sessions detected"
assert unexpected_sessions == set(), "Unexpected pilot sessions detected"

print(pilot_events_df)
print("Total pilot events:", len(pilot_events_df))


print("Event distribution:")
print(pilot_events_df["event_name"].value_counts())

print("Events per session:")
print(pilot_events_df.groupby("session_id").size())


test_event = create_event(
    1,
    first_session["session_id"],
    "homepage_view",
    first_session["session_start"]
)

print(test_event)


assert test_event == first_event, "Event dictionaries do not match"

assert limit <= len(pilot_events_df) <= limit * 3, (
    "Unexpected pilot event count"
)

assert pilot_events_df["event_id"].is_unique, "Duplicate event IDs"


search_sessions = set(
    pilot_events_df.loc[
        pilot_events_df["event_name"] == "search",
        "session_id"
    ]
)

browse_sessions = set(
    pilot_events_df.loc[
        pilot_events_df["event_name"] == "browse",
        "session_id"
    ]
)

product_view_sessions = set(
    pilot_events_df.loc[
        pilot_events_df["event_name"] == "product_view",
        "session_id"
    ]
)


search_product_sessions = (
    search_sessions & product_view_sessions
)

browse_product_sessions = (
    browse_sessions & product_view_sessions
)

all_sessions = set(pilot_events_df["session_id"])

discovery_sessions = (
    search_sessions | browse_sessions
)

abandoned_sessions = all_sessions - discovery_sessions

search_conversion_rate = calculate_conversion_rate(
    len(search_product_sessions),
    len(search_sessions) 
)

browse_conversion_rate = calculate_conversion_rate(
    len(browse_product_sessions),
    len(browse_sessions)
)

discovery_product_sessions = (
    discovery_sessions & product_view_sessions
)

overall_conversion_rate = calculate_conversion_rate(
    len(product_view_sessions),
    len(all_sessions)
)

discovery_conversion_rate = calculate_conversion_rate(
    len(discovery_product_sessions),
    len(discovery_sessions)
)

homepage_abandonment_rate = calculate_conversion_rate(
    len(abandoned_sessions),
    len(all_sessions)
)

print("Overall conversion rate:", format_percentage(overall_conversion_rate))

print("Discovery conversion rate:", format_percentage(discovery_conversion_rate))

print("Homepage abandonment rate:", format_percentage(homepage_abandonment_rate))

print("Total sessions:", len(all_sessions))
print("Discovery sessions:", len(discovery_sessions))
print("Abandoned sessions:", len(abandoned_sessions))

print("Search conversion rate:", format_percentage(search_conversion_rate))
print("Browse conversion rate:", format_percentage(browse_conversion_rate))

print("Total search sessions:", len(search_sessions))

print("Total browse sessions:", len(browse_sessions))

print("Search-led product views:", len(search_product_sessions))

print("Browse-led product views:", len(browse_product_sessions))


print("Search sessions:", search_sessions)
print("Product view sessions:", product_view_sessions)

invalid_product_view_sessions = detect_invalid_product_dependencies(
    pilot_events_df
)

print("Invalid product view sessions:", invalid_product_view_sessions)
print("Total invalid sessions:", len(invalid_product_view_sessions))


journey_df = pilot_events_df.pivot(
    index="session_id",
    columns="event_name",
    values="event_time"
)

print("Customer journey timestamps:")
print(journey_df)


invalid_product_chronology = detect_invalid_product_chronology(
    journey_df
)

print("Invalid product chronology:")
print(invalid_product_chronology)

print(
    "Total chronology violations:",
    invalid_product_chronology.sum()
)

assert not invalid_product_chronology.any(), (
    "Product view occurred before or at the earliest discovery event"
)

assert not invalid_product_view_sessions, (
    "Product view detected without a search or browse event"
)

print("All pilot validation checks passed.")
import pandas as pd

def create_event(event_id, session_id, event_name, event_time):
    return {
        "event_id": event_id,
        "session_id": session_id,
        "event_name": event_name,
        "event_time": event_time
    }

def detect_invalid_product_chronology(journey_df):

    timestamps = journey_df.reindex(
        columns=["search", "browse", "product_view"]
    )

    timestamps = timestamps.apply(
        pd.to_datetime,
        utc=True
    ).astype("datetime64[ns, UTC]")

    earliest_discovery = timestamps[
        ["search", "browse"]
    ].min(axis=1)

    return (
        timestamps["product_view"].notna()
        & earliest_discovery.notna()
        & (timestamps["product_view"] <= earliest_discovery)
    )

def choose_discovery_path(random_number):
    if random_number < 0.80:
        return "search"

    elif random_number < 0.95:
        return "browse"

    else:
        return "abandon"


def detect_invalid_product_dependencies(events_df):

    search_sessions = set(
        events_df.loc[
            events_df["event_name"] == "search",
            "session_id"
        ]
    )

    browse_sessions = set(
        events_df.loc[
            events_df["event_name"] == "browse",
            "session_id"
        ]
    )

    product_view_sessions = set(
        events_df.loc[
            events_df["event_name"] == "product_view",
            "session_id"
        ]
    )

    discovery_sessions = search_sessions | browse_sessions

    return product_view_sessions - discovery_sessions


def calculate_conversion_rate(numerator, denominator):

    if denominator == 0:
        return None

    else: 
        return (numerator / denominator) * 100


def format_percentage(rate):
    if rate is None:
        return "N/A"

    return f"{rate:.2f}%"


def reconcile_session_population(expected_sessions_df, events_df):
    expected_sessions = set(expected_sessions_df["session_id"])
    observed_sessions = set(events_df["session_id"])

    missing_sessions = expected_sessions - observed_sessions
    unexpected_sessions = observed_sessions - expected_sessions

    return missing_sessions, unexpected_sessions


def count_null_session_ids(df):
    return df["session_id"].isna().sum()
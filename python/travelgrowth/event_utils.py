def create_event(event_id, session_id, event_name, event_time):
    return {
        "event_id": event_id,
        "session_id": session_id,
        "event_name": event_name,
        "event_time": event_time
    }

def detect_invalid_product_chronology(journey_df):
    return (
        journey_df["product_view"].notna()
        & journey_df["search"].notna()
        & (journey_df["product_view"] <= journey_df["search"])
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
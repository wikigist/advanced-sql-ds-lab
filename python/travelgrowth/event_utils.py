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
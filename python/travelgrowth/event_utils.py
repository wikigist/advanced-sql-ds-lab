def create_event(event_id, session_id, event_name, event_time):
    return {
        "event_id": event_id,
        "session_id": session_id,
        "event_name": event_name,
        "event_time": event_time
    }
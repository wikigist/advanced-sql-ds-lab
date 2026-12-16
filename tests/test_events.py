import pandas as pd

from python.travelgrowth.event_utils import create_event


def test_create_event():

    # Arrange
    event_time = pd.Timestamp("2025-06-01 10:00:00", tz="UTC")

    expected = {
        "event_id": 1,
        "session_id": 100,
        "event_name": "homepage_view",
        "event_time": event_time
    }

    # Act
    actual = create_event(
        1,
        100,
        "homepage_view",
        event_time
    )

    # Assert
    assert actual == expected


def test_create_search_event():
    # Arrange
     
    event_time = pd.Timestamp("2025-06-01 10:00:00", tz="UTC")

    expected = {
        "event_id": 1,
        "session_id": 100,
        "event_name": "search",
        "event_time": event_time
    }

    # Act
    actual = create_event(
        1,
        100,
        "search",
        event_time
    )

    # Assert
    assert actual == expected
import pandas as pd
import pytest

from python.travelgrowth.event_utils import (
    create_event,
    detect_invalid_product_chronology,
    choose_discovery_path,
    detect_invalid_product_dependencies,
    calculate_conversion_rate,
    format_percentage,
    reconcile_session_population,
    count_null_session_ids
)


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

def test_detect_invalid_product_chronology():

    # Arrange
    journey_df = pd.DataFrame({
        "search": pd.to_datetime([
            "2025-06-01 10:00:30",
            "2025-06-01 10:01:15",
            "2025-06-01 10:00:30",
            "2025-06-01 10:00:30"
        ], utc=True),

        "product_view": pd.to_datetime([
            "2025-06-01 10:01:15",
            "2025-06-01 10:00:30",
            "2025-06-01 10:00:30",
            None
        ], utc=True)
    }, index=[101, 102, 103, 104])

    expected = [False, True, True, False]

    # Act
    actual = detect_invalid_product_chronology(journey_df)

    # Assert
    assert actual.tolist() == expected

def test_choose_discovery_path():

    # Arrange
    random_numbers = [0.00, 0.50, 0.79, 0.80, 0.94, 0.95, 0.99]

    expected = [
        "search",
        "search",
        "search",
        "browse",
        "browse",
        "abandon",
        "abandon"
    ]

    # Act
    actual = []

    for number in random_numbers:
        actual.append(choose_discovery_path(number))

    # Assert
    assert actual == expected

def test_detect_invalid_product_dependencies():

    # Arrange
    events_df = pd.DataFrame({
        "session_id": [
            101, 101,
            102, 102,
            103,
            104,
            105
        ],
        "event_name": [
            "search", "product_view",
            "browse", "product_view",
            "product_view",
            "search",
            "homepage_view"
        ]
    })

    expected = {103}

    # Act
    actual = detect_invalid_product_dependencies(events_df)

    # Assert
    assert actual == expected


def test_alternative_product_chronology():

    # Arrange
    journey_df = pd.DataFrame({
        "search": pd.to_datetime([
            "2025-06-01 10:01:00",
            None,
            None,
            "2025-06-01 10:05:00",
            None,
            None,
            "2025-06-01 10:01:00"
        ], utc=True),

        "browse": pd.to_datetime([
            None,
            "2025-06-01 10:01:00",
            "2025-06-01 10:03:00",
            "2025-06-01 10:01:00",
            None,
            "2025-06-01 10:02:00",
            None
        ], utc=True),

        "product_view": pd.to_datetime([
            "2025-06-01 10:03:00",
            "2025-06-01 10:03:00",
            "2025-06-01 10:01:00",
            "2025-06-01 10:03:00",
            "2025-06-01 10:03:00",
            "2025-06-01 10:02:00",
            None
        ], utc=True)

    }, index=[301, 302, 303, 304, 305, 306, 307])

    expected = [
        False, False, True, False,
        False, True, False
    ]

    # Act
    actual = detect_invalid_product_chronology(journey_df)

    # Assert
    assert actual.tolist() == expected


def test_chronology_without_search_column(): 
    journey_df = pd.DataFrame({
    
    "browse": pd.to_datetime([
        "2025-06-01 10:01:00",
        "2025-06-01 10:04:00",
        "2025-06-01 10:05:00",
        "2025-06-01 10:01:00"
        ], utc=True),

        "product_view": pd.to_datetime([
        "2025-06-01 10:03:00",
        "2025-06-01 10:02:00",
        "2025-06-01 10:05:00",
        None
        ], utc=True)
    }, index=[501, 502, 503, 504])
    
    expected = [
        False, True, True, False
        ]

    actual = detect_invalid_product_chronology(journey_df)

    assert actual.tolist() == expected


def test_calculate_conversion_rate():
    test_cases = [
        (480, 800),
        (45, 150),
        (0, 100),
        (0, 0)
        ]
    
    expected = [60.0, 30.0, 0.0, None]
    
    # actual = [calculate_conversion_rate(num, den) for num, den in test_cases]

    actual = []

    for numerator, denominator in test_cases:
        actual.append(calculate_conversion_rate(numerator, denominator))

    assert actual == expected


def test_format_percentage():

    # Arrange
    test_cases = [
        56.756756,
        33.333333,
        49.0,
        0.0,
        None,
        100.0
    ]

    expected = [
        "56.76%",
        "33.33%",
        "49.00%",
        "0.00%",
        "N/A",
        "100.00%"
    ]

    actual = [
        format_percentage(rate)
        for rate in test_cases
    ]

    assert actual == expected


def test_reconcile_session_population():

    # Arrange
    expected_sessions_df = pd.DataFrame({
        "session_id": [101, 102, 103, 104, 105]
    })

    events_df = pd.DataFrame({
        "session_id": [101, 101, 102, 104, 105, 999]
    })

    expected_missing = {103}
    expected_unexpected = {999}

    actual_missing, actual_unexpected = reconcile_session_population(
        expected_sessions_df,
        events_df
    )

    assert actual_missing == expected_missing
    assert actual_unexpected == expected_unexpected


def test_reconcile_perfect_population():
        # Arrange
    expected_sessions_df = pd.DataFrame({
        "session_id": [301, 302, 303]
    })

    events_df = pd.DataFrame({
        "session_id": [301, 301, 302, 303, 303]
    })

    expected_missing = set()
    expected_unexpected = set()

    actual_missing, actual_unexpected = reconcile_session_population(
        expected_sessions_df,
        events_df
    )

    assert actual_missing == expected_missing
    assert actual_unexpected == expected_unexpected


def test_reconcile_no_observed_events():
            # Arrange
    expected_sessions_df = pd.DataFrame({
        "session_id": [401, 402, 403]
    })

    events_df = pd.DataFrame({
        "session_id": []
    })

    expected_missing = {401, 402, 403}
    expected_unexpected = set()

    actual_missing, actual_unexpected = reconcile_session_population(
        expected_sessions_df,
        events_df
    )

    assert actual_missing == expected_missing
    assert actual_unexpected == expected_unexpected


def test_reconcile_no_expected_sessions():
                # Arrange
    expected_sessions_df = pd.DataFrame({
        "session_id": []
    })

    events_df = pd.DataFrame({
        "session_id": [501, 501, 502, 503]
    })

    expected_missing = set()
    expected_unexpected = {501, 502, 503}

    actual_missing, actual_unexpected = reconcile_session_population(
        expected_sessions_df,
        events_df
    )

    assert actual_missing == expected_missing
    assert actual_unexpected == expected_unexpected


def test_reconcile_both_populations_empty():
    expected_sessions_df = pd.DataFrame({
        "session_id": []
    })

    events_df = pd.DataFrame({
        "session_id": []
    })

    expected_missing = set()
    expected_unexpected = set()

    actual_missing, actual_unexpected = reconcile_session_population(
        expected_sessions_df,
        events_df
    )

    assert actual_missing == expected_missing
    assert actual_unexpected == expected_unexpected


def test_count_null_session_ids():

    test_cases = [
        [101, 102, 103],
        [101, None, 103],
        [None, None, 103],
        [None, None, None],
        []
        
        ]

    expected = [0, 1, 2, 3, 0]

    actual = []

    for case in test_cases:
        df = pd.DataFrame({
            "session_id": case
        })

        actual.append(count_null_session_ids(df))

    assert actual == expected
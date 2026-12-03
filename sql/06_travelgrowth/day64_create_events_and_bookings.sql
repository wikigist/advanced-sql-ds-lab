-- Day 64: TravelGrowth events and bookings

CREATE TABLE IF NOT EXISTS travelgrowth.events (
    event_id BIGINT PRIMARY KEY,
    session_id BIGINT NOT NULL REFERENCES travelgrowth.sessions(session_id),
    event_name TEXT NOT NULL,
    event_time TIMESTAMPTZ NOT NULL
);


CREATE TABLE IF NOT EXISTS travelgrowth.bookings (
    booking_id BIGINT PRIMARY KEY,
    session_id BIGINT NOT NULL REFERENCES travelgrowth.sessions(session_id),
    booking_time TIMESTAMPTZ NOT NULL,
    booking_value NUMERIC(12, 2) NOT NULL,
    commission_rate NUMERIC(5, 4) NOT NULL,
    booking_status TEXT NOT NULL
);
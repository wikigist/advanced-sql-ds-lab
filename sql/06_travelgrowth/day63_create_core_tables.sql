-- Day 63: TravelGrowth core tables

CREATE TABLE IF NOT EXISTS travelgrowth.users (
    user_id BIGINT PRIMARY KEY,
    signup_date DATE NOT NULL,
    country TEXT NOT NULL,
    acquisition_channel TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS travelgrowth.sessions (
    session_id BIGINT PRIMARY KEY,
    user_id BIGINT REFERENCES travelgrowth.users(user_id),
    session_start TIMESTAMPTZ NOT NULL,
    device_type TEXT NOT NULL,
    traffic_source TEXT NOT NULL
);
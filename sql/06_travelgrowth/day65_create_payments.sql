-- Day 65: TravelGrowth payments

CREATE TABLE IF NOT EXISTS travelgrowth.payments (
    payment_id BIGINT PRIMARY KEY,
    booking_id BIGINT NOT NULL REFERENCES travelgrowth.bookings(booking_id),
    payment_time TIMESTAMPTZ NOT NULL,
    payment_amount NUMERIC(12, 2) NOT NULL,
    payment_method TEXT NOT NULL,
    payment_status TEXT NOT NULL
);
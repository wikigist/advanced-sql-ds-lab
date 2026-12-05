-- Day 66: TravelGrowth data validation constraints

ALTER TABLE travelgrowth.bookings
ADD CONSTRAINT chk_booking_value
CHECK (booking_value > 0);

ALTER TABLE travelgrowth.bookings
ADD CONSTRAINT chk_commission_rate
CHECK (commission_rate BETWEEN 0 AND 1);

ALTER TABLE travelgrowth.bookings
ADD CONSTRAINT chk_booking_status
CHECK (booking_status IN ('Confirmed', 'Cancelled', 'Completed'));

ALTER TABLE travelgrowth.payments
ADD CONSTRAINT chk_payment_amount
CHECK (payment_amount > 0);

ALTER TABLE travelgrowth.payments
ADD CONSTRAINT chk_payment_status
CHECK (payment_status IN ('Successful', 'Failed', 'Pending'));
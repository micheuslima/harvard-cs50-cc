-- Locate the theft report and establish the time window.
SELECT description FROM crime_scene_reports
WHERE street = 'Humphrey Street' AND (year, month, day) = (2025, 7, 28);

-- Read the interviews mentioning the bakery.
SELECT name, transcript FROM interviews
WHERE (year, month, day) = (2025, 7, 28) AND transcript LIKE '%bakery%';

-- Identify vehicles that left the bakery within ten minutes of the theft.
SELECT license_plate FROM bakery_security_logs
WHERE activity = 'exit' AND (year, month, day, hour) = (2025, 7, 28, 10)
  AND minute BETWEEN 15 AND 25;

-- Link ATM withdrawals on Leggett Street to their account holders.
SELECT bank_accounts.person_id
FROM atm_transactions JOIN bank_accounts USING (account_number)
WHERE (year, month, day) = (2025, 7, 28)
  AND atm_location = 'Leggett Street' AND transaction_type = 'withdraw';

-- Check the first outbound flight on the following day and its destination.
SELECT flights.id, flights.hour, flights.minute, destination.city
FROM flights
JOIN airports AS origin ON origin.id = flights.origin_airport_id
JOIN airports AS destination ON destination.id = flights.destination_airport_id
WHERE origin.city = 'Fiftyville' AND (year, month, day) = (2025, 7, 29)
ORDER BY flights.hour, flights.minute LIMIT 1;

-- Link matching passengers to the security, ATM, and call records.
WITH first_flight AS (
    SELECT f.id, f.destination_airport_id
    FROM flights AS f JOIN airports AS a ON a.id = f.origin_airport_id
    WHERE a.city = 'Fiftyville' AND (f.year, f.month, f.day) = (2025, 7, 29)
    ORDER BY f.hour, f.minute LIMIT 1
)
SELECT DISTINCT suspect.name AS thief, destination.city, contact.name AS accomplice
FROM first_flight AS flight
JOIN airports AS destination ON destination.id = flight.destination_airport_id
JOIN passengers AS manifest ON manifest.flight_id = flight.id
JOIN people AS suspect ON suspect.passport_number = manifest.passport_number
JOIN bakery_security_logs AS exit_log ON exit_log.license_plate = suspect.license_plate
JOIN bank_accounts AS account ON account.person_id = suspect.id
JOIN atm_transactions AS atm ON atm.account_number = account.account_number
JOIN phone_calls AS call ON call.caller = suspect.phone_number
JOIN people AS contact ON contact.phone_number = call.receiver
WHERE (exit_log.year, exit_log.month, exit_log.day, exit_log.hour) = (2025, 7, 28, 10)
  AND exit_log.minute BETWEEN 15 AND 25 AND exit_log.activity = 'exit'
  AND (atm.year, atm.month, atm.day) = (2025, 7, 28)
  AND atm.atm_location = 'Leggett Street' AND atm.transaction_type = 'withdraw'
  AND (call.year, call.month, call.day) = (2025, 7, 28) AND call.duration < 60;

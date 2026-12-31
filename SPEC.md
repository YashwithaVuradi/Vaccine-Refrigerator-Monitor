
# Vaccine Refrigerator Monitor - Specification

## Project
A monitoring system for vaccine refrigerators at village health centers.

The system receives temperature readings, detects unsafe conditions, and sends alerts to prevent vaccine damage.

## Temperature Rules

- SAFE_MIN = 2.0°C
- SAFE_MAX = 8.0°C
- FREEZING = 0.0°C
- LIMIT = 30 minutes

## Functional Requirements

1. Temperatures between 2°C and 8°C, inclusive, are safe.
2. If the temperature stays outside the safe range continuously for 30 minutes, send a WARNING alert.
3. If the temperature drops below 0°C, send a CRITICAL alert immediately.
4. If no temperature reading is received for 30 minutes, send a SENSOR LOST alert.
5. Each alert type must be sent only once for the same ongoing problem.
6. When the temperature returns to the safe range, reset the unsafe period and allow alerts for new problems.
7. A CRITICAL alert must prevent a WARNING alert for the same ongoing problem.
8. Temperature readings must arrive in chronological order. Reject older readings with ValueError.

## Alert Types

- WARNING: Temperature has remained outside the safe range for 30 minutes.
- CRITICAL: Temperature has dropped below 0°C.
- SENSOR LOST: No temperature reading has been received for 30 minutes.

## Implementation Requirements

- Use Python.
- Use Python standard library only.
- Implement a FridgeMonitor class.
- Store the fridge ID, last reading time, unsafe period start, and alerts already sent.
- Provide add_reading() and check_sensor() methods.
- Send alerts using a notification callback.
- Do not use real patient data.

## Testing

Run acceptance tests using:

python -m pytest -q

All acceptance tests must pass.

## Demonstration

Run the demonstration using:

python demo.py

The expected alerts are:

minute  40: Village-07 WARNING
minute  60: Village-07 CRITICAL
minute  90: Village-07 SENSOR LOST

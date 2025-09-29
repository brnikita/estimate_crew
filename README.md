# Estimate Crew

## Task Description

Mini-challenge: Implement a Python function named `estimate_crew(volume_cuft, bulky_count, stair_flights, long_distance)` using these rules:

### Rules

1. Start with 2 crew members
2. If `volume_cuft > 480`, add 1 crew
3. For every 2 bulky items (0–1 = 0, 2–3 = 1, 4–5 = 2, …), add 1 crew
4. If `stair_flights >= 3`, add 1 crew
5. If `long_distance` is `True`, add 1 crew
6. Return the final crew size as an integer

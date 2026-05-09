# Task 2: AI Travel Planner

This part is a small travel planner. It uses three Python knowledge bases: places, food, and wines. The planner takes a destination, budget, number of days, diet needs, and interests, then makes a basic trip plan.

## Files

| File | Purpose |
|------|---------|
| `planner.py` | Main travel planner class |
| `demo.py` | Runs a few example trips |
| `knowledge_bases/places.py` | Destination and attraction data |
| `knowledge_bases/food.py` | Cuisine and dish data |
| `knowledge_bases/wines.py` | Wine data and helper functions |

## How it works

1. Look up the destination.
2. Estimate the daily cost.
3. Pick local foods and filter them for diet restrictions.
4. Recommend wines based on country, food, and budget.
5. Build a simple day-by-day itinerary.
6. Print the cost breakdown.

## Run

```bash
cd 2_travel_planner
python demo.py
```

# demo.py
# A few sample runs for the travel planner.

from planner import TravelPlanner, print_plan


planner = TravelPlanner()

print("\n" + "=" * 60)
print("AI Travel Planner Demo")
print("=" * 60)

print("\nExample 1: 5-day Rome trip")
plan = planner.plan_trip(
    destination="Rome",
    days=5,
    budget_per_day=150,
    dietary_restrictions=[],
    interests=["history", "art"],
    style="mid",
)
print_plan(plan)

print("Example 2: 4-day budget Barcelona trip, vegan")
plan = planner.plan_trip(
    destination="Barcelona",
    days=4,
    budget_per_day=80,
    dietary_restrictions=["vegan"],
    interests=["architecture", "beach"],
    style="budget",
)
print_plan(plan)

print("Example 3: 3-day luxury Paris trip")
plan = planner.plan_trip(
    destination="Paris",
    days=3,
    budget_per_day=400,
    dietary_restrictions=[],
    interests=["art", "food"],
    style="luxury",
)
print_plan(plan)

print("=" * 60)
print("Wine search: good wines for steak under 25")
print("=" * 60)
results = planner.recommend_wine_for_food("steak", max_price=25)
for name, wine in results[:4]:
    print(
        f"{name:<22} {wine['type']:<8} {wine['price_per_bottle']:>3}/bottle "
        f"rating {wine['rating']} ({wine['region']})"
    )

print("\n" + "=" * 60)
print("Destination cost comparison")
print("=" * 60)
comparison = planner.compare_destinations(["Rome", "Paris", "Barcelona", "Kyoto"], style="mid")
for dest, info in comparison.items():
    tags = ", ".join(info["tags"][:3])
    print(f"{dest:<12} {info['currency']} {info['daily_cost']:>4}/day  tags: {tags}")

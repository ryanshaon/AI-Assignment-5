# planner.py
# Main file for the travel planner.

from knowledge_bases.places import PLACES, estimate_daily_cost, get_attractions
from knowledge_bases.wines import WINES, find_by_food, find_by_budget, find_by_country
from knowledge_bases.food import CUISINES, get_dishes_for_diet


class TravelPlanner:
    def __init__(self):
        self.places = PLACES
        self.wines = WINES
        self.cuisines = CUISINES

    def plan_trip(self, destination, days, budget_per_day,
                  dietary_restrictions=None, interests=None, style="mid"):
        """Make a trip plan for one destination."""
        dietary_restrictions = dietary_restrictions or []
        interests = interests or []

        if destination not in self.places:
            available = ", ".join(self.places.keys())
            return {"error": f"I do not have data for {destination}. Try one of these: {available}"}

        place = self.places[destination]
        daily_cost = estimate_daily_cost(destination, style)

        return {
            "destination": destination,
            "country": place["country"],
            "days": days,
            "style": style,
            "budget_per_day": budget_per_day,
            "estimated_daily_cost": daily_cost,
            "budget_status": self._budget_status(budget_per_day, daily_cost),
            "best_time_to_visit": self._best_months_str(place["best_months"]),
            "cuisine_recommendations": self._food_plan(place, dietary_restrictions),
            "wine_recommendations": self._wine_plan(place, style),
            "itinerary": self._build_itinerary(destination, days, interests),
            "cost_breakdown": self._cost_breakdown(destination, days, style),
            "travel_tips": self._travel_tips(place),
        }

    def _food_plan(self, place, dietary_restrictions):
        result = []

        for cuisine_name in place.get("cuisine", []):
            if cuisine_name not in self.cuisines:
                continue

            cuisine = self.cuisines[cuisine_name]
            result.append({
                "cuisine": cuisine_name,
                "recommended_dishes": get_dishes_for_diet(cuisine_name, dietary_restrictions)[:4],
                "meal_cost_range": cuisine["meal_cost"],
                "wine_pairings": cuisine.get("wine_pairings", [])[:3],
                "tips": cuisine.get("tips", ""),
            })

        return result

    def _wine_plan(self, place, style):
        country = place["country"]
        max_price = {"budget": 15, "mid": 30, "luxury": 100}[style]

        # Prefer local wines, but also allow other wines that fit the budget.
        local = find_by_country(country)
        affordable = find_by_budget(max_price)
        picks = {**affordable, **local}
        picks = {k: v for k, v in picks.items() if v["price_per_bottle"] <= max_price}

        sorted_picks = sorted(picks.items(), key=lambda item: item[1]["rating"], reverse=True)
        return [
            {
                "name": name,
                "type": wine["type"],
                "region": wine["region"],
                "price_per_bottle": wine["price_per_bottle"],
                "rating": wine["rating"],
                "pairs_with": wine["pairs_with"][:3],
            }
            for name, wine in sorted_picks[:3]
        ]

    def _build_itinerary(self, destination, days, interests):
        attractions = get_attractions(destination)

        if interests:
            interest_types = self._interests_to_types(interests)
            preferred = [a for a in attractions if a["type"].lower() in interest_types]
            other = [a for a in attractions if a["type"].lower() not in interest_types]
            attractions = preferred + other

        itinerary = []
        pool = list(attractions)
        hours_per_day = 8.0

        for day_num in range(1, days + 1):
            activities = []
            hours_used = 0.0

            while pool and hours_used < hours_per_day:
                attraction = pool.pop(0)
                if hours_used + attraction["duration_hours"] <= hours_per_day:
                    activities.append(attraction)
                    hours_used += attraction["duration_hours"]
                else:
                    pool.insert(0, attraction)
                    break

            itinerary.append({
                "day": day_num,
                "activities": activities,
                "entry_fees": sum(a["entry_fee"] for a in activities),
            })

        return itinerary

    def _cost_breakdown(self, destination, days, style):
        place = self.places[destination]
        meal_style = "fine_dining" if style == "luxury" else style
        hotel = place["avg_hotel_per_night"][style] * days
        meals = place["avg_meal_cost"][meal_style] * 3 * days
        transport = place["transport_day_pass"] * days
        attraction_fees = sum(a["entry_fee"] for a in place["attractions"])
        total = hotel + meals + transport + attraction_fees

        return {
            "accommodation": hotel,
            "meals": meals,
            "local_transport": transport,
            "attraction_entry_fees": attraction_fees,
            "total_estimated": total,
            "currency": place["currency"],
            "note": "Flights are not included. These are rough estimates.",
        }

    def _budget_status(self, budget, estimated):
        diff = budget - estimated
        if diff >= 20:
            return f"comfortable, about {diff:.0f} per day left"
        if diff >= 0:
            return "tight, but still within budget"
        return f"over budget by about {abs(diff):.0f} per day"

    def _best_months_str(self, months):
        names = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun",
                 "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        return ", ".join(names[m] for m in months)

    def _interests_to_types(self, interests):
        mapping = {
            "history": ["historical"],
            "art": ["art"],
            "nature": ["nature"],
            "food": ["food"],
            "architecture": ["architecture"],
            "beach": ["beach"],
            "culture": ["cultural", "religious"],
            "sport": ["sport"],
        }
        types = set()
        for interest in interests:
            types.update(mapping.get(interest.lower(), [interest.lower()]))
        return types

    def _travel_tips(self, place):
        tips = [f"Best months to visit: {self._best_months_str(place['best_months'])}."]
        for cuisine_name in place.get("cuisine", []):
            if cuisine_name in self.cuisines and self.cuisines[cuisine_name].get("tips"):
                tips.append(self.cuisines[cuisine_name]["tips"])
        return tips

    def recommend_wine_for_food(self, food_keyword, max_price=None):
        matches = find_by_food(food_keyword)
        if max_price:
            matches = {k: v for k, v in matches.items() if v["price_per_bottle"] <= max_price}
        return sorted(matches.items(), key=lambda item: item[1]["rating"], reverse=True)

    def compare_destinations(self, destinations, style="mid"):
        result = {}
        for dest in destinations:
            if dest in self.places:
                result[dest] = {
                    "daily_cost": estimate_daily_cost(dest, style),
                    "currency": self.places[dest]["currency"],
                    "tags": self.places[dest]["tags"],
                }
        return result


def print_plan(plan):
    if "error" in plan:
        print(f"Error: {plan['error']}")
        return

    print("\n" + "=" * 60)
    print(f"Trip plan for {plan['destination']}, {plan['country']}")
    print("=" * 60)
    print(f"Days: {plan['days']}")
    print(f"Style: {plan['style']}")
    print(f"Budget check: {plan['budget_status']}")
    print(f"Best time: {plan['best_time_to_visit']}")

    print("\nFood and wine")
    for cuisine in plan["cuisine_recommendations"]:
        print(f"- {cuisine['cuisine']}")
        print(f"  Dishes: {', '.join(cuisine['recommended_dishes'])}")
        print(f"  Wine ideas: {', '.join(cuisine['wine_pairings'])}")
        if cuisine["tips"]:
            print(f"  Tip: {cuisine['tips']}")

    print("\nRecommended wines")
    for wine in plan["wine_recommendations"]:
        print(
            f"- {wine['name']} ({wine['type']}, {wine['region']}), "
            f"{wine['price_per_bottle']}/bottle, rating {wine['rating']}"
        )

    print("\nItinerary")
    for day in plan["itinerary"]:
        print(f"Day {day['day']}:")
        if not day["activities"]:
            print("  No more attractions listed.")
        for activity in day["activities"]:
            fee = activity["entry_fee"] if activity["entry_fee"] else "free"
            print(f"  - {activity['name']} ({activity['duration_hours']}h, {fee})")

    print("\nCost estimate")
    cb = plan["cost_breakdown"]
    print(f"Accommodation:   {cb['currency']} {cb['accommodation']:.0f}")
    print(f"Meals:           {cb['currency']} {cb['meals']:.0f}")
    print(f"Local transport: {cb['currency']} {cb['local_transport']:.0f}")
    print(f"Attraction fees: {cb['currency']} {cb['attraction_entry_fees']:.0f}")
    print("-" * 35)
    print(f"Total:           {cb['currency']} {cb['total_estimated']:.0f}")
    print(f"Note: {cb['note']}")

    if plan["travel_tips"]:
        print("\nExtra tips")
        for tip in plan["travel_tips"]:
            print(f"- {tip}")

    print()

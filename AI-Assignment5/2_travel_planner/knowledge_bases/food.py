# food.py
# Food and cuisine knowledge base.
# Links cuisines to their dishes, dietary info, cost ranges, and wine region
# so the planner can make joined recommendations.

CUISINES = {
    "Italian": {
        "countries": ["Italy"],
        "signature_dishes": [
            "pasta carbonara", "pizza margherita", "risotto", "osso buco",
            "tiramisu", "gelato", "bruschetta", "arancini",
        ],
        "vegetarian_dishes": ["pasta pomodoro", "margherita pizza", "risotto primavera", "bruschetta"],
        "vegan_dishes": ["pasta aglio e olio", "bruschetta", "focaccia"],
        "gluten_free_options": True,
        "common_allergens": ["gluten", "dairy", "eggs"],
        "meal_cost": {"budget": 12, "mid": 28, "fine_dining": 70},
        "wine_pairings": ["Chianti Classico", "Pinot Grigio", "Barolo", "Prosecco"],
        "meal_times": {"lunch": "12:30-14:30", "dinner": "20:00-22:00"},
        "tips": "Italians eat late, and restaurants often do not open for dinner before 7:30pm.",
    },
    "French": {
        "countries": ["France"],
        "signature_dishes": [
            "croissant", "coq au vin", "bouillabaisse", "crepes",
            "ratatouille", "creme brulee", "steak frites", "onion soup",
        ],
        "vegetarian_dishes": ["ratatouille", "onion soup", "salade nicoise (no tuna)", "crepes"],
        "vegan_dishes": ["ratatouille", "pain au levain"],
        "gluten_free_options": False,
        "common_allergens": ["gluten", "dairy", "eggs", "shellfish"],
        "meal_cost": {"budget": 15, "mid": 40, "fine_dining": 100},
        "wine_pairings": ["Bordeaux Rouge", "Sauvignon Blanc", "Champagne Brut"],
        "meal_times": {"lunch": "12:00-14:00", "dinner": "19:30-21:30"},
        "tips": "A proper French lunch can take a while, so budget extra time.",
    },
    "Spanish": {
        "countries": ["Spain"],
        "signature_dishes": [
            "paella", "patatas bravas", "jamon iberico", "tortilla espanola",
            "gazpacho", "churros", "pulpo a la gallega", "croquetas",
        ],
        "vegetarian_dishes": ["patatas bravas", "gazpacho", "tortilla espanola", "pimientos de padron"],
        "vegan_dishes": ["gazpacho", "pan con tomate", "patatas bravas"],
        "gluten_free_options": True,
        "common_allergens": ["gluten", "eggs", "shellfish", "nuts"],
        "meal_cost": {"budget": 10, "mid": 25, "fine_dining": 65},
        "wine_pairings": ["Rioja Reserva", "Albarino", "Tempranillo Joven"],
        "meal_times": {"lunch": "14:00-16:00", "dinner": "21:00-23:00"},
        "tips": "Tapas are usually free with drinks at the bar in many Spanish towns.",
    },
    "Catalan": {
        "countries": ["Spain"],
        "signature_dishes": [
            "pa amb tomaquet", "fideua", "crema catalana", "escalivada",
            "butifarra", "calcots",
        ],
        "vegetarian_dishes": ["pa amb tomaquet", "escalivada", "crema catalana"],
        "vegan_dishes": ["pa amb tomaquet", "escalivada"],
        "gluten_free_options": True,
        "common_allergens": ["gluten", "eggs", "nuts"],
        "meal_cost": {"budget": 12, "mid": 30, "fine_dining": 80},
        "wine_pairings": ["Albarino", "Rioja Reserva"],
        "meal_times": {"lunch": "14:00-16:00", "dinner": "21:00-23:00"},
        "tips": "Barcelona has many famous restaurants, so it can be worth splurging once.",
    },
    "Japanese": {
        "countries": ["Japan"],
        "signature_dishes": [
            "sushi", "ramen", "tempura", "tonkatsu", "yakitori",
            "takoyaki", "okonomiyaki", "miso soup", "udon",
        ],
        "vegetarian_dishes": ["vegetable tempura", "zaru soba", "miso soup", "onigiri (veggie)"],
        "vegan_dishes": ["zaru soba (no dashi)", "inari sushi", "edamame"],
        "gluten_free_options": True,
        "common_allergens": ["soy", "gluten", "shellfish", "fish", "eggs"],
        "meal_cost": {"budget": 8, "mid": 22, "fine_dining": 80},
        "wine_pairings": ["Riesling", "Champagne Brut", "Pinot Grigio"],
        "meal_times": {"lunch": "11:30-14:00", "dinner": "18:00-21:00"},
        "tips": "Ramen shops often have ticket vending machines, so pick your order before sitting down.",
    },
    "American": {
        "countries": ["USA"],
        "signature_dishes": [
            "burger", "BBQ ribs", "clam chowder", "hot dog",
            "cheesecake", "mac and cheese", "fried chicken",
        ],
        "vegetarian_dishes": ["veggie burger", "mac and cheese", "grilled cheese"],
        "vegan_dishes": ["veggie burger (no cheese)", "salads"],
        "gluten_free_options": True,
        "common_allergens": ["gluten", "dairy", "eggs", "peanuts"],
        "meal_cost": {"budget": 15, "mid": 35, "fine_dining": 90},
        "wine_pairings": ["Malbec", "Sauvignon Blanc"],
        "meal_times": {"lunch": "11:00-14:00", "dinner": "17:30-21:00"},
        "tips": "Portion sizes in the US are large, so sharing an appetizer is normal.",
    },
    "Greek": {
        "countries": ["Greece"],
        "signature_dishes": [
            "moussaka", "souvlaki", "tzatziki", "spanakopita",
            "baklava", "horiatiki (Greek salad)", "grilled octopus",
        ],
        "vegetarian_dishes": ["spanakopita", "horiatiki", "tzatziki", "dolmades"],
        "vegan_dishes": ["horiatiki (no feta)", "dolmades", "fasolada"],
        "gluten_free_options": True,
        "common_allergens": ["gluten", "dairy", "nuts"],
        "meal_cost": {"budget": 12, "mid": 28, "fine_dining": 65},
        "wine_pairings": ["Sauvignon Blanc", "Riesling"],
        "meal_times": {"lunch": "13:00-15:00", "dinner": "20:00-23:00"},
        "tips": "Restaurants near tourist spots can be pricey. Walking one street back usually helps.",
    },
    "Mediterranean": {
        "countries": ["Greece", "Italy", "Spain", "France"],
        "signature_dishes": [
            "hummus", "falafel", "grilled seafood", "mezze platter",
            "pita bread", "stuffed peppers",
        ],
        "vegetarian_dishes": ["hummus", "falafel", "stuffed peppers", "mezze"],
        "vegan_dishes": ["hummus", "falafel", "tabbouleh"],
        "gluten_free_options": True,
        "common_allergens": ["gluten", "sesame", "nuts"],
        "meal_cost": {"budget": 10, "mid": 25, "fine_dining": 60},
        "wine_pairings": ["Sauvignon Blanc", "Albarino", "Prosecco"],
        "meal_times": {"lunch": "13:00-15:00", "dinner": "20:00-22:30"},
        "tips": "Fresh seafood is always a safe bet in coastal Mediterranean towns.",
    },
}


def get_dishes_for_diet(cuisine_name, dietary_restrictions):
    """
    Return recommended dishes for a cuisine given dietary restrictions.
    dietary_restrictions: list like ['vegetarian'], ['vegan'], or []
    """
    if cuisine_name not in CUISINES:
        return []

    cuisine = CUISINES[cuisine_name]
    restrictions = [r.lower() for r in dietary_restrictions]

    if "vegan" in restrictions:
        return cuisine.get("vegan_dishes", [])
    if "vegetarian" in restrictions:
        return cuisine.get("vegetarian_dishes", [])
    return cuisine.get("signature_dishes", [])


def find_cuisines_for_destination(destination_cuisines):
    """Return cuisine data for a list of cuisine names."""
    return {c: CUISINES[c] for c in destination_cuisines if c in CUISINES}

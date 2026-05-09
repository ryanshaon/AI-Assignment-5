# places.py
# Tourist places knowledge base.
# Each destination includes attractions (with entry fees), typical costs,
# best travel months, and tags that describe the vibe of the place.

PLACES = {
    "Rome": {
        "country": "Italy",
        "continent": "Europe",
        "currency": "EUR",
        "language": "Italian",
        "best_months": [3, 4, 5, 9, 10],   # spring and autumn are nicest
        "climate": "Mediterranean",
        "avg_hotel_per_night": {
            "budget": 60,
            "mid": 120,
            "luxury": 280,
        },
        "avg_meal_cost": {
            "budget": 12,
            "mid": 30,
            "fine_dining": 75,
        },
        "transport_day_pass": 7,
        "attractions": [
            {"name": "Colosseum",            "type": "historical",  "duration_hours": 2.5, "entry_fee": 16},
            {"name": "Vatican Museums",      "type": "cultural",    "duration_hours": 3.0, "entry_fee": 20},
            {"name": "Trevi Fountain",       "type": "landmark",    "duration_hours": 0.5, "entry_fee": 0},
            {"name": "Roman Forum",          "type": "historical",  "duration_hours": 2.0, "entry_fee": 12},
            {"name": "Borghese Gallery",     "type": "art",         "duration_hours": 2.0, "entry_fee": 15},
            {"name": "Pantheon",             "type": "historical",  "duration_hours": 1.0, "entry_fee": 5},
            {"name": "Piazza Navona",        "type": "landmark",    "duration_hours": 1.0, "entry_fee": 0},
        ],
        "cuisine": ["Italian"],
        "tags": ["historical", "romantic", "cultural", "architecture", "art", "food"],
    },
    "Paris": {
        "country": "France",
        "continent": "Europe",
        "currency": "EUR",
        "language": "French",
        "best_months": [4, 5, 6, 9, 10],
        "climate": "Temperate",
        "avg_hotel_per_night": {
            "budget": 80,
            "mid": 160,
            "luxury": 400,
        },
        "avg_meal_cost": {
            "budget": 15,
            "mid": 40,
            "fine_dining": 100,
        },
        "transport_day_pass": 8,
        "attractions": [
            {"name": "Eiffel Tower",         "type": "landmark",    "duration_hours": 2.0, "entry_fee": 26},
            {"name": "Louvre Museum",        "type": "art",         "duration_hours": 4.0, "entry_fee": 17},
            {"name": "Notre-Dame Cathedral", "type": "historical",  "duration_hours": 1.0, "entry_fee": 0},
            {"name": "Musee d'Orsay",        "type": "art",         "duration_hours": 3.0, "entry_fee": 16},
            {"name": "Versailles",           "type": "historical",  "duration_hours": 5.0, "entry_fee": 20},
            {"name": "Montmartre",           "type": "neighbourhood","duration_hours": 2.0, "entry_fee": 0},
            {"name": "Centre Pompidou",      "type": "art",         "duration_hours": 2.0, "entry_fee": 15},
        ],
        "cuisine": ["French"],
        "tags": ["romantic", "art", "fashion", "cultural", "food", "architecture"],
    },
    "Barcelona": {
        "country": "Spain",
        "continent": "Europe",
        "currency": "EUR",
        "language": "Spanish",
        "best_months": [4, 5, 6, 9, 10],
        "climate": "Mediterranean",
        "avg_hotel_per_night": {
            "budget": 55,
            "mid": 110,
            "luxury": 250,
        },
        "avg_meal_cost": {
            "budget": 10,
            "mid": 25,
            "fine_dining": 70,
        },
        "transport_day_pass": 10,
        "attractions": [
            {"name": "Sagrada Familia",      "type": "architecture","duration_hours": 2.5, "entry_fee": 26},
            {"name": "Park Guell",           "type": "architecture","duration_hours": 2.0, "entry_fee": 10},
            {"name": "La Boqueria Market",   "type": "food",        "duration_hours": 1.5, "entry_fee": 0},
            {"name": "Gothic Quarter",       "type": "historical",  "duration_hours": 2.0, "entry_fee": 0},
            {"name": "Camp Nou",             "type": "sport",       "duration_hours": 2.0, "entry_fee": 28},
            {"name": "MNAC",                 "type": "art",         "duration_hours": 2.5, "entry_fee": 12},
            {"name": "Barceloneta Beach",    "type": "beach",       "duration_hours": 3.0, "entry_fee": 0},
        ],
        "cuisine": ["Spanish", "Catalan"],
        "tags": ["beach", "architecture", "food", "nightlife", "cultural", "art"],
    },
    "Kyoto": {
        "country": "Japan",
        "continent": "Asia",
        "currency": "JPY",
        "language": "Japanese",
        "best_months": [3, 4, 10, 11],   # cherry blossoms and autumn leaves
        "climate": "Humid subtropical",
        "avg_hotel_per_night": {
            "budget": 50,
            "mid": 120,
            "luxury": 350,
        },
        "avg_meal_cost": {
            "budget": 8,
            "mid": 25,
            "fine_dining": 80,
        },
        "transport_day_pass": 6,
        "attractions": [
            {"name": "Fushimi Inari Shrine", "type": "religious",   "duration_hours": 2.0, "entry_fee": 0},
            {"name": "Arashiyama Bamboo",    "type": "nature",      "duration_hours": 1.5, "entry_fee": 0},
            {"name": "Kinkaku-ji (Golden Pavilion)", "type": "religious", "duration_hours": 1.5, "entry_fee": 5},
            {"name": "Nijo Castle",          "type": "historical",  "duration_hours": 2.0, "entry_fee": 6},
            {"name": "Gion District",        "type": "cultural",    "duration_hours": 2.0, "entry_fee": 0},
            {"name": "Philosopher's Path",   "type": "nature",      "duration_hours": 1.0, "entry_fee": 0},
        ],
        "cuisine": ["Japanese"],
        "tags": ["temples", "nature", "culture", "history", "tranquil", "photography"],
    },
    "New York": {
        "country": "USA",
        "continent": "North America",
        "currency": "USD",
        "language": "English",
        "best_months": [4, 5, 9, 10],
        "climate": "Humid continental",
        "avg_hotel_per_night": {
            "budget": 100,
            "mid": 200,
            "luxury": 500,
        },
        "avg_meal_cost": {
            "budget": 15,
            "mid": 40,
            "fine_dining": 120,
        },
        "transport_day_pass": 13,
        "attractions": [
            {"name": "Metropolitan Museum",  "type": "art",         "duration_hours": 4.0, "entry_fee": 25},
            {"name": "Central Park",         "type": "nature",      "duration_hours": 3.0, "entry_fee": 0},
            {"name": "Statue of Liberty",    "type": "landmark",    "duration_hours": 3.0, "entry_fee": 24},
            {"name": "Empire State Building","type": "landmark",    "duration_hours": 1.5, "entry_fee": 44},
            {"name": "Brooklyn Bridge",      "type": "landmark",    "duration_hours": 1.0, "entry_fee": 0},
            {"name": "MoMA",                 "type": "art",         "duration_hours": 3.0, "entry_fee": 25},
            {"name": "Times Square",         "type": "landmark",    "duration_hours": 1.0, "entry_fee": 0},
        ],
        "cuisine": ["American", "Italian", "Chinese", "Japanese"],
        "tags": ["city", "culture", "food", "shopping", "art", "iconic"],
    },
    "Santorini": {
        "country": "Greece",
        "continent": "Europe",
        "currency": "EUR",
        "language": "Greek",
        "best_months": [5, 6, 9, 10],
        "climate": "Mediterranean",
        "avg_hotel_per_night": {
            "budget": 70,
            "mid": 180,
            "luxury": 600,
        },
        "avg_meal_cost": {
            "budget": 15,
            "mid": 35,
            "fine_dining": 90,
        },
        "transport_day_pass": 5,
        "attractions": [
            {"name": "Oia Sunset",           "type": "landmark",    "duration_hours": 2.0, "entry_fee": 0},
            {"name": "Akrotiri Archaeological Site", "type": "historical", "duration_hours": 2.0, "entry_fee": 12},
            {"name": "Caldera Boat Tour",    "type": "nature",      "duration_hours": 4.0, "entry_fee": 35},
            {"name": "Red Beach",            "type": "beach",       "duration_hours": 3.0, "entry_fee": 0},
            {"name": "Santo Winery",         "type": "food",        "duration_hours": 2.0, "entry_fee": 10},
        ],
        "cuisine": ["Greek", "Mediterranean"],
        "tags": ["romantic", "beach", "scenic", "island", "photography", "luxury"],
    },
}


def find_by_tags(tags):
    """Return destinations that match ALL of the given tags."""
    tags_lower = [t.lower() for t in tags]
    return {
        name: p for name, p in PLACES.items()
        if all(t in [x.lower() for x in p["tags"]] for t in tags_lower)
    }


def find_by_month(month):
    """Return destinations recommended for a given month (1-12)."""
    return {name: p for name, p in PLACES.items() if month in p["best_months"]}


def estimate_daily_cost(destination, style="mid"):
    """Rough daily cost estimate (hotel + meals + transport)."""
    if destination not in PLACES:
        return None
    p = PLACES[destination]
    meal_style = "fine_dining" if style == "luxury" else style
    hotel = p["avg_hotel_per_night"][style]
    meals = p["avg_meal_cost"][meal_style] * 3
    transport = p["transport_day_pass"]
    return hotel + meals + transport


def get_attractions(destination, interest_types=None):
    """Return attractions for a destination, optionally filtered by type."""
    if destination not in PLACES:
        return []
    attractions = PLACES[destination]["attractions"]
    if interest_types:
        types_lower = [t.lower() for t in interest_types]
        attractions = [a for a in attractions if a["type"].lower() in types_lower]
    return attractions

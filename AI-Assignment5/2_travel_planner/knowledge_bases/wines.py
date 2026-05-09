# wines.py
# Wine knowledge base.
# I kept the data small so it is easy to read.
#
# Each entry has: type, region, country, flavour notes, food pairings,
# approximate price per bottle, and a rating out of 5.

WINES = {
    "Chianti Classico": {
        "type": "red",
        "country": "Italy",
        "region": "Tuscany",
        "grape": "Sangiovese",
        "flavor": ["cherry", "earthy", "tannic", "spice"],
        "pairs_with": ["pizza", "pasta", "steak", "aged cheese", "lamb"],
        "price_per_bottle": 22,
        "rating": 4.3,
        "body": "medium",
        "occasions": ["dinner", "casual", "wine_tasting"],
    },
    "Pinot Grigio": {
        "type": "white",
        "country": "Italy",
        "region": "Veneto",
        "grape": "Pinot Grigio",
        "flavor": ["crisp", "citrus", "pear", "light"],
        "pairs_with": ["seafood", "salad", "light pasta", "chicken", "sushi"],
        "price_per_bottle": 14,
        "rating": 3.9,
        "body": "light",
        "occasions": ["lunch", "casual", "aperitivo"],
    },
    "Barolo": {
        "type": "red",
        "country": "Italy",
        "region": "Piedmont",
        "grape": "Nebbiolo",
        "flavor": ["tar", "roses", "cherry", "leather", "truffles"],
        "pairs_with": ["braised beef", "truffle dishes", "aged cheese", "venison"],
        "price_per_bottle": 55,
        "rating": 4.7,
        "body": "full",
        "occasions": ["fine_dining", "special_occasion", "wine_tasting"],
    },
    "Sauvignon Blanc": {
        "type": "white",
        "country": "France",
        "region": "Loire Valley",
        "grape": "Sauvignon Blanc",
        "flavor": ["grassy", "citrus", "herbal", "tropical"],
        "pairs_with": ["goat cheese", "salad", "seafood", "chicken", "vegetables"],
        "price_per_bottle": 18,
        "rating": 4.1,
        "body": "light",
        "occasions": ["lunch", "casual", "garden_party"],
    },
    "Bordeaux Rouge": {
        "type": "red",
        "country": "France",
        "region": "Bordeaux",
        "grape": "Cabernet Sauvignon blend",
        "flavor": ["blackcurrant", "cedar", "tobacco", "tannic"],
        "pairs_with": ["lamb", "beef", "steak", "hard cheese", "duck"],
        "price_per_bottle": 35,
        "rating": 4.5,
        "body": "full",
        "occasions": ["dinner", "fine_dining", "special_occasion"],
    },
    "Rioja Reserva": {
        "type": "red",
        "country": "Spain",
        "region": "La Rioja",
        "grape": "Tempranillo",
        "flavor": ["vanilla", "oak", "plum", "leather"],
        "pairs_with": ["lamb", "pork", "tapas", "chorizo", "manchego"],
        "price_per_bottle": 20,
        "rating": 4.2,
        "body": "medium",
        "occasions": ["dinner", "casual", "tapas_night"],
    },
    "Albarino": {
        "type": "white",
        "country": "Spain",
        "region": "Galicia",
        "grape": "Albarino",
        "flavor": ["peach", "apricot", "citrus", "floral"],
        "pairs_with": ["seafood", "shellfish", "grilled fish", "tapas"],
        "price_per_bottle": 16,
        "rating": 4.0,
        "body": "light",
        "occasions": ["lunch", "casual", "beach"],
    },
    "Riesling": {
        "type": "white",
        "country": "Germany",
        "region": "Mosel",
        "grape": "Riesling",
        "flavor": ["apple", "honey", "mineral", "floral", "petrol notes"],
        "pairs_with": ["spicy food", "asian cuisine", "pork", "duck", "fruit desserts"],
        "price_per_bottle": 19,
        "rating": 4.3,
        "body": "light",
        "occasions": ["dinner", "casual", "dessert"],
    },
    "Malbec": {
        "type": "red",
        "country": "Argentina",
        "region": "Mendoza",
        "grape": "Malbec",
        "flavor": ["blackberry", "plum", "chocolate", "smoky"],
        "pairs_with": ["steak", "barbecue", "burger", "pizza", "blue cheese"],
        "price_per_bottle": 17,
        "rating": 4.2,
        "body": "full",
        "occasions": ["dinner", "casual", "barbecue"],
    },
    "Champagne Brut": {
        "type": "sparkling",
        "country": "France",
        "region": "Champagne",
        "grape": "Chardonnay / Pinot Noir blend",
        "flavor": ["brioche", "citrus", "yeast", "toasty"],
        "pairs_with": ["oysters", "canapés", "sushi", "fried chicken", "caviar"],
        "price_per_bottle": 45,
        "rating": 4.6,
        "body": "light",
        "occasions": ["celebration", "aperitivo", "fine_dining", "special_occasion"],
    },
    "Prosecco": {
        "type": "sparkling",
        "country": "Italy",
        "region": "Veneto",
        "grape": "Glera",
        "flavor": ["green apple", "pear", "white peach", "floral"],
        "pairs_with": ["light appetisers", "prosciutto", "melon", "light pasta"],
        "price_per_bottle": 12,
        "rating": 3.8,
        "body": "light",
        "occasions": ["aperitivo", "casual", "brunch"],
    },
    "Tempranillo Joven": {
        "type": "red",
        "country": "Spain",
        "region": "Castilla y Leon",
        "grape": "Tempranillo",
        "flavor": ["strawberry", "raspberry", "light tannins"],
        "pairs_with": ["tapas", "pizza", "pasta", "chicken"],
        "price_per_bottle": 10,
        "rating": 3.7,
        "body": "light",
        "occasions": ["casual", "picnic", "everyday"],
    },
}


def find_by_food(food_keyword):
    """Return wines that pair with a given food keyword."""
    food_lower = food_keyword.lower()
    return {
        name: w for name, w in WINES.items()
        if any(food_lower in pair.lower() for pair in w["pairs_with"])
    }


def find_by_budget(max_price):
    """Return wines at or below max_price per bottle."""
    return {name: w for name, w in WINES.items() if w["price_per_bottle"] <= max_price}


def find_by_type(wine_type):
    """Return wines of a given type (red, white, sparkling)."""
    return {name: w for name, w in WINES.items() if w["type"] == wine_type.lower()}


def find_by_country(country):
    return {name: w for name, w in WINES.items() if w["country"].lower() == country.lower()}


def top_rated(n=5):
    sorted_wines = sorted(WINES.items(), key=lambda kv: kv[1]["rating"], reverse=True)
    return dict(sorted_wines[:n])

# demo.py
# Builds a travel knowledge graph and runs a few example queries.

from kg_builder import KnowledgeGraph


def build_travel_kg():
    kg = KnowledgeGraph("Travel Knowledge Graph")

    for continent in ["Europe", "Asia", "North America"]:
        kg.add_entity(continent, "Continent")

    countries = {
        "Italy": "Europe",
        "France": "Europe",
        "Spain": "Europe",
        "Greece": "Europe",
        "Japan": "Asia",
        "USA": "North America",
    }
    for country, continent in countries.items():
        kg.add_entity(country, "Country")
        kg.add_relation(country, "locatedIn", continent)

    cities = {
        "Rome": ("Italy", "historical cultural food"),
        "Paris": ("France", "romantic art food fashion"),
        "Barcelona": ("Spain", "beach architecture food nightlife"),
        "Santorini": ("Greece", "romantic beach scenic"),
        "Kyoto": ("Japan", "temples nature culture"),
        "New York": ("USA", "city art food shopping"),
    }
    for city, (country, tags) in cities.items():
        kg.add_entity(city, "City", tags=tags)
        kg.add_relation(city, "locatedIn", country)

    attractions = [
        ("Colosseum", "Rome", "Historical Site", 16),
        ("Vatican Museums", "Rome", "Museum", 20),
        ("Trevi Fountain", "Rome", "Landmark", 0),
        ("Eiffel Tower", "Paris", "Landmark", 26),
        ("Louvre Museum", "Paris", "Museum", 17),
        ("Sagrada Familia", "Barcelona", "Architecture", 26),
        ("Park Guell", "Barcelona", "Park", 10),
        ("Fushimi Inari Shrine", "Kyoto", "Religious Site", 0),
        ("Arashiyama Bamboo", "Kyoto", "Nature", 0),
        ("Metropolitan Museum", "New York", "Museum", 25),
        ("Central Park", "New York", "Park", 0),
        ("Oia Sunset", "Santorini", "Landmark", 0),
    ]
    for name, city, attraction_type, fee in attractions:
        kg.add_entity(name, "Attraction", attraction_type=attraction_type, entry_fee=fee)
        kg.add_relation(name, "locatedIn", city)
        kg.add_relation(city, "hasAttraction", name)

    cuisines = {
        "Italian Cuisine": ["Rome", "pizza", "pasta", "tiramisu"],
        "French Cuisine": ["Paris", "croissant", "coq au vin", "creme brulee"],
        "Spanish Cuisine": ["Barcelona", "paella", "tapas", "churros"],
        "Japanese Cuisine": ["Kyoto", "sushi", "ramen", "tempura"],
        "Greek Cuisine": ["Santorini", "moussaka", "souvlaki", "baklava"],
        "American Cuisine": ["New York", "burger", "BBQ", "cheesecake"],
    }
    for cuisine_name, (city, *dishes) in cuisines.items():
        kg.add_entity(cuisine_name, "Cuisine", example_dishes=", ".join(dishes))
        kg.add_relation(city, "famousFor", cuisine_name)
        kg.add_relation(cuisine_name, "originatesFrom", city)

    wines = [
        ("Chianti Classico", "Italy", "red", "Tuscany"),
        ("Barolo", "Italy", "red", "Piedmont"),
        ("Pinot Grigio", "Italy", "white", "Veneto"),
        ("Bordeaux Rouge", "France", "red", "Bordeaux"),
        ("Champagne Brut", "France", "sparkling", "Champagne"),
        ("Rioja Reserva", "Spain", "red", "La Rioja"),
        ("Albarino", "Spain", "white", "Galicia"),
    ]
    for wine_name, country, wine_type, region in wines:
        kg.add_entity(wine_name, "Wine", wine_type=wine_type, region=region)
        kg.add_relation(wine_name, "producedIn", country)
        kg.add_relation(country, "produces", wine_name)

    pairings = [
        ("Chianti Classico", "pairsWithCuisine", "Italian Cuisine"),
        ("Barolo", "pairsWithCuisine", "Italian Cuisine"),
        ("Bordeaux Rouge", "pairsWithCuisine", "French Cuisine"),
        ("Champagne Brut", "pairsWithCuisine", "French Cuisine"),
        ("Rioja Reserva", "pairsWithCuisine", "Spanish Cuisine"),
        ("Albarino", "pairsWithCuisine", "Spanish Cuisine"),
    ]
    for subject, relation, obj in pairings:
        kg.add_relation(subject, relation, obj)

    for style in ["Budget Travel", "Luxury Travel", "Backpacking", "Family Travel"]:
        kg.add_entity(style, "TravelStyle")

    style_city = [
        ("Rome", "Budget Travel"),
        ("Rome", "Family Travel"),
        ("Paris", "Luxury Travel"),
        ("Paris", "Family Travel"),
        ("Barcelona", "Budget Travel"),
        ("Barcelona", "Backpacking"),
        ("Santorini", "Luxury Travel"),
        ("Santorini", "Budget Travel"),
        ("Kyoto", "Budget Travel"),
        ("Kyoto", "Family Travel"),
        ("New York", "Luxury Travel"),
        ("New York", "Budget Travel"),
    ]
    for city, style in style_city:
        kg.add_relation(city, "suitableFor", style)

    return kg


def print_results(label, items):
    print(f"\n{label}:")
    if not items:
        print("  No results")
        return
    if isinstance(items, list):
        for item in items:
            print(f"  - {item}")
    else:
        for key, value in items.items():
            print(f"  {key}: {value}")


if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("Task 3: Knowledge Graph Demo")
    print("=" * 60)

    print("\nBuilding the graph...")
    kg = build_travel_kg()

    stats = kg.stats()
    print("\nGraph stats")
    print(f"Nodes: {stats['nodes']}")
    print(f"Edges: {stats['edges']}")
    print(f"Entity types: {stats['entity_types']}")
    print(f"Relation types: {stats['relation_types']}")

    eu_cities = [
        city for city in kg.find_by_type("City")
        if kg.query_pattern(subject=city, relation="locatedIn", obj="Italy")
        or kg.query_pattern(subject=city, relation="locatedIn", obj="France")
        or kg.query_pattern(subject=city, relation="locatedIn", obj="Spain")
        or kg.query_pattern(subject=city, relation="locatedIn", obj="Greece")
    ]
    print_results("European cities", eu_cities)

    kyoto_attractions = kg.find_related("Kyoto", relation="hasAttraction")
    print_results("Attractions in Kyoto", [item["entity"] for item in kyoto_attractions])

    italian_wines = kg.query_pattern(subject="Italy", relation="produces")
    print_results("Wines produced in Italy", [obj for _, _, obj in italian_wines])

    rome_famous = kg.find_related("Rome", relation="famousFor")
    print_results("Rome is famous for", [item["entity"] for item in rome_famous])

    wine_pairings = kg.query_pattern(relation="pairsWithCuisine", obj="Italian Cuisine")
    print_results("Wines for Italian Cuisine", [subject for subject, _, _ in wine_pairings])

    budget_cities = kg.query_pattern(relation="suitableFor", obj="Budget Travel")
    print_results("Budget travel cities", [subject for subject, _, _ in budget_cities])

    path = kg.find_path("Rome", "Barolo")
    if path:
        print("\nShortest path from Rome to Barolo:")
        print("  " + " -> ".join(path))

    paris_neighbours = kg.get_neighbours("Paris", max_depth=2)
    print_results("Entities within 2 hops of Paris", sorted(list(paris_neighbours))[:10])

    print("\nSample triples")
    for subject, relation, obj in kg.to_triples()[:10]:
        print(f"  ({subject}) --[{relation}]--> ({obj})")

    print("\nSaving graph image...")
    kg.visualize(
        title="Travel Knowledge Graph",
        save_path="travel_kg.png",
        highlight_nodes={"Rome", "Paris", "Barcelona"},
    )

    print("\nDone.")

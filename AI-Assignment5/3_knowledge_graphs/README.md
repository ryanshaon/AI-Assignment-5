# Task 3: Knowledge Graphs

This task builds a small knowledge graph about travel. A knowledge graph stores facts as triples:

```text
subject --relation--> object
```

Example:

```text
Rome --locatedIn--> Italy
Rome --famousFor--> Italian Cuisine
```

I used NetworkX because it is easy to use and does not need a separate database.

## Files

| File | Purpose |
|------|---------|
| `kg_builder.py` | Small wrapper class for creating and querying the graph |
| `demo.py` | Builds the graph and runs sample queries |

## What the demo shows

- Cities in Europe
- Attractions in Kyoto
- Wines produced in Italy
- What Rome is famous for
- Shortest path between two entities
- A graph image saved as `travel_kg.png`

## Run

```bash
cd 3_knowledge_graphs
python demo.py
```

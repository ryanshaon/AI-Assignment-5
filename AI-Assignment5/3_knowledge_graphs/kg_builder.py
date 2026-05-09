# kg_builder.py
# Small helper class for making and querying a knowledge graph.

import json

import networkx as nx


class KnowledgeGraph:
    def __init__(self, name="Knowledge Graph"):
        self.name = name
        self.graph = nx.MultiDiGraph()

    def add_entity(self, name, entity_type, **properties):
        self.graph.add_node(name, type=entity_type, **properties)
        return self

    def add_relation(self, subject, relation, obj):
        """Add a directed relation: subject --relation--> object."""
        if subject not in self.graph:
            self.graph.add_node(subject, type="unknown")
        if obj not in self.graph:
            self.graph.add_node(obj, type="unknown")
        self.graph.add_edge(subject, obj, relation=relation)
        return self

    def load_triples(self, triples):
        for subject, relation, obj in triples:
            self.add_relation(subject, relation, obj)

    def get_entity(self, name):
        if name not in self.graph:
            return None
        return {"name": name, **self.graph.nodes[name]}

    def find_by_type(self, entity_type):
        return [
            name for name, data in self.graph.nodes(data=True)
            if data.get("type", "").lower() == entity_type.lower()
        ]

    def find_related(self, entity, relation=None, direction="out"):
        if entity not in self.graph:
            return []

        results = []

        if direction in ("out", "both"):
            for _, neighbour, data in self.graph.out_edges(entity, data=True):
                rel = data.get("relation", "")
                if relation is None or rel == relation:
                    results.append({"entity": neighbour, "relation": rel, "direction": "out"})

        if direction in ("in", "both"):
            for source, _, data in self.graph.in_edges(entity, data=True):
                rel = data.get("relation", "")
                if relation is None or rel == relation:
                    results.append({"entity": source, "relation": rel, "direction": "in"})

        return results

    def find_path(self, source, target):
        try:
            return nx.shortest_path(self.graph.to_undirected(), source, target)
        except (nx.NetworkXNoPath, nx.NodeNotFound):
            return None

    def query_pattern(self, subject=None, relation=None, obj=None):
        """Triple query. Use None as a wildcard."""
        results = []
        for s, o, data in self.graph.edges(data=True):
            r = data.get("relation", "")
            if subject is not None and s != subject:
                continue
            if relation is not None and r != relation:
                continue
            if obj is not None and o != obj:
                continue
            results.append((s, r, o))
        return results

    def get_neighbours(self, entity, max_depth=1):
        if entity not in self.graph:
            return set()

        undirected = self.graph.to_undirected()
        visited = {entity}
        frontier = {entity}

        for _ in range(max_depth):
            next_frontier = set()
            for node in frontier:
                next_frontier.update(set(undirected.neighbors(node)) - visited)
            visited.update(next_frontier)
            frontier = next_frontier

        visited.discard(entity)
        return visited

    def stats(self):
        type_counts = {}
        for _, data in self.graph.nodes(data=True):
            entity_type = data.get("type", "unknown")
            type_counts[entity_type] = type_counts.get(entity_type, 0) + 1

        relation_counts = {}
        for _, _, data in self.graph.edges(data=True):
            relation = data.get("relation", "unknown")
            relation_counts[relation] = relation_counts.get(relation, 0) + 1

        return {
            "nodes": self.graph.number_of_nodes(),
            "edges": self.graph.number_of_edges(),
            "entity_types": type_counts,
            "relation_types": relation_counts,
        }

    def to_triples(self):
        return [(s, data.get("relation", ""), o) for s, o, data in self.graph.edges(data=True)]

    def to_json(self, filepath=None):
        data = {
            "nodes": [{"id": name, **node_data} for name, node_data in self.graph.nodes(data=True)],
            "edges": [
                {"from": s, "relation": edge_data.get("relation"), "to": o}
                for s, o, edge_data in self.graph.edges(data=True)
            ],
        }
        if filepath:
            with open(filepath, "w") as f:
                json.dump(data, f, indent=2)
        return data

    def visualize(self, title=None, save_path=None, figsize=(16, 11), highlight_nodes=None):
        try:
            import matplotlib.pyplot as plt
            import matplotlib.patches as mpatches
        except ImportError:
            print("matplotlib is not installed, so the graph image was skipped.")
            return

        fig, ax = plt.subplots(figsize=figsize)
        ax.set_title(title or self.name, fontsize=14, fontweight="bold")
        ax.axis("off")

        palette = ["#4C9BE8", "#E8794C", "#4CE87A", "#E8D44C",
                   "#C44CE8", "#4CE8D4", "#E84C6B", "#A0A0A0"]
        types = sorted({data.get("type", "?") for _, data in self.graph.nodes(data=True)})
        type_color = {entity_type: palette[i % len(palette)] for i, entity_type in enumerate(types)}

        node_colors = [
            type_color.get(self.graph.nodes[node].get("type", "?"), "#A0A0A0")
            for node in self.graph.nodes()
        ]
        if highlight_nodes:
            node_colors = [
                "#FF4444" if node in highlight_nodes else color
                for node, color in zip(self.graph.nodes(), node_colors)
            ]

        pos = nx.spring_layout(self.graph, seed=42, k=2.2)
        nx.draw_networkx_nodes(self.graph, pos, node_color=node_colors, node_size=1400, alpha=0.9, ax=ax)
        nx.draw_networkx_labels(self.graph, pos, font_size=7, font_weight="bold", ax=ax)

        edge_labels = {}
        for s, o, data in self.graph.edges(data=True):
            if (s, o) not in edge_labels:
                edge_labels[(s, o)] = data.get("relation", "")

        nx.draw_networkx_edges(
            self.graph,
            pos,
            edgelist=list(edge_labels.keys()),
            arrows=True,
            arrowsize=15,
            connectionstyle="arc3,rad=0.1",
            ax=ax,
        )
        nx.draw_networkx_edge_labels(self.graph, pos, edge_labels=edge_labels, font_size=6, ax=ax)

        legend_handles = [
            mpatches.Patch(color=color, label=entity_type)
            for entity_type, color in type_color.items()
        ]
        ax.legend(handles=legend_handles, loc="upper left", fontsize=8)

        plt.tight_layout()
        if save_path:
            plt.savefig(save_path, dpi=120, bbox_inches="tight")
            print(f"Graph saved to {save_path}")
        plt.show()

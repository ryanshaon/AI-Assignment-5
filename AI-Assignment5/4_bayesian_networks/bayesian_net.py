# bayesian_net.py
# Small Bayesian network implementation for boolean variables.

import itertools


class BayesianNode:
    def __init__(self, name, parents, cpt):
        self.name = name
        self.parents = parents
        self.cpt = cpt

    def probability(self, value, assignment):
        parent_values = tuple(assignment[parent] for parent in self.parents)
        p_true = self.cpt[parent_values]
        return p_true if value else 1.0 - p_true

    def __repr__(self):
        return f"BayesianNode({self.name}, parents={self.parents})"


class BayesianNetwork:
    def __init__(self, name="Bayesian Network"):
        self.name = name
        self.nodes = {}
        self.order = []

    def add_node(self, node):
        self.nodes[node.name] = node
        self.order.append(node.name)
        return self

    def joint_probability(self, assignment):
        """Find P(all variables) for a complete assignment."""
        prob = 1.0
        for name in self.order:
            node = self.nodes[name]
            prob *= node.probability(assignment[name], assignment)
        return prob

    def query(self, query_var, evidence):
        """Find P(query_var=True | evidence) by full enumeration."""
        hidden = [var for var in self.order if var != query_var and var not in evidence]

        prob_true = 0.0
        prob_false = 0.0

        for hidden_values in itertools.product([True, False], repeat=len(hidden)):
            assignment = dict(evidence)
            for var, value in zip(hidden, hidden_values):
                assignment[var] = value

            assignment[query_var] = True
            prob_true += self.joint_probability(assignment)

            assignment[query_var] = False
            prob_false += self.joint_probability(assignment)

        total = prob_true + prob_false
        if total == 0:
            return 0.0
        return prob_true / total

    def query_all(self, evidence):
        results = {}
        for var in self.order:
            if var not in evidence:
                results[var] = self.query(var, evidence)
        return results

    def most_likely_explanation(self, evidence):
        """Brute-force search for the most likely complete assignment."""
        hidden = [var for var in self.order if var not in evidence]
        best_prob = -1.0
        best_assignment = None

        for hidden_values in itertools.product([True, False], repeat=len(hidden)):
            assignment = dict(evidence)
            for var, value in zip(hidden, hidden_values):
                assignment[var] = value

            prob = self.joint_probability(assignment)
            if prob > best_prob:
                best_prob = prob
                best_assignment = dict(assignment)

        return best_assignment, best_prob

    def describe(self):
        print(f"\nNetwork: {self.name}")
        print(f"Variables: {', '.join(self.order)}")

        for name in self.order:
            node = self.nodes[name]
            if not node.parents:
                p = node.cpt[()]
                print(f"\n{name} (root)")
                print(f"  P({name}=True)  = {p:.3f}")
                print(f"  P({name}=False) = {1 - p:.3f}")
            else:
                print(f"\n{name}, parents: {node.parents}")
                for key, p_true in node.cpt.items():
                    condition = ", ".join(f"{parent}={value}" for parent, value in zip(node.parents, key))
                    print(f"  P({name}=True | {condition}) = {p_true:.3f}")


def build_medical_network():
    """Build the example Flu/Covid symptom network."""
    net = BayesianNetwork("Medical Diagnosis")

    flu = BayesianNode("Flu", parents=[], cpt={
        (): 0.08,
    })

    covid = BayesianNode("Covid", parents=[], cpt={
        (): 0.04,
    })

    fever = BayesianNode("Fever", parents=["Flu", "Covid"], cpt={
        (True, True): 0.96,
        (True, False): 0.80,
        (False, True): 0.85,
        (False, False): 0.02,
    })

    cough = BayesianNode("Cough", parents=["Covid"], cpt={
        (True,): 0.80,
        (False,): 0.12,
    })

    loss_of_taste = BayesianNode("LossOfTaste", parents=["Covid"], cpt={
        (True,): 0.70,
        (False,): 0.01,
    })

    net.add_node(flu)
    net.add_node(covid)
    net.add_node(fever)
    net.add_node(cough)
    net.add_node(loss_of_taste)

    return net

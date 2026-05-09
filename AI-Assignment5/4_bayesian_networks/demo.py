# demo.py
# Runs example Bayesian network queries.

from bayesian_net import build_medical_network


def bar(prob, width=30):
    filled = int(round(prob * width))
    return "[" + "#" * filled + "." * (width - filled) + f"] {prob:.1%}"


def print_section(title):
    print("\n" + "-" * 60)
    print(title)
    print("-" * 60)


def print_query(net, evidence, query_vars=("Covid", "Flu")):
    evidence_text = ", ".join(f"{key}={'Yes' if value else 'No'}" for key, value in evidence.items())
    print(f"\nEvidence: {evidence_text if evidence_text else 'none'}\n")

    for var in query_vars:
        if var in evidence:
            prob = 1.0 if evidence[var] else 0.0
            print(f"P({var}=True | evidence) = {bar(prob)}  observed")
        else:
            prob = net.query(var, evidence)
            print(f"P({var}=True | evidence) = {bar(prob)}")


if __name__ == "__main__":
    net = build_medical_network()

    print("\n" + "=" * 60)
    print("Task 4: Bayesian Network Demo")
    print("=" * 60)

    print_section("Network")
    net.describe()

    print_section("Query 1: no evidence")
    print_query(net, evidence={})

    print_section("Query 2: fever only")
    print("Fever can happen with either flu or Covid, so both probabilities go up.")
    print_query(net, evidence={"Fever": True})

    print_section("Query 3: fever and cough")
    print("Cough makes Covid more likely in this example network.")
    print_query(net, evidence={"Fever": True, "Cough": True})

    print_section("Query 4: fever, cough, and loss of taste")
    print("Loss of taste is strong evidence for Covid in this model.")
    print_query(net, evidence={"Fever": True, "Cough": True, "LossOfTaste": True})

    print_section("Query 5: cough but no fever")
    print("This keeps the probability lower than the fever+cough case.")
    print_query(net, evidence={"Fever": False, "Cough": True})

    print_section("Query 6: no symptoms")
    print_query(net, evidence={"Fever": False, "Cough": False, "LossOfTaste": False})

    print_section("Query 7: posterior for all unknown variables")
    evidence = {"Fever": True, "Cough": True, "LossOfTaste": True}
    posteriors = net.query_all(evidence)
    for var, prob in posteriors.items():
        print(f"P({var}=True) = {bar(prob)}")

    print_section("Query 8: most likely explanation")
    mle, mle_prob = net.most_likely_explanation(
        evidence={"Fever": True, "Cough": True}
    )
    for var, value in mle.items():
        marker = " (observed)" if var in ["Fever", "Cough"] else ""
        print(f"{var:<12} = {value}{marker}")
    print(f"\nJoint probability: {mle_prob:.6f}")

    print_section("Short summary")
    p_prior = net.query("Covid", {})
    p_fever_cough = net.query("Covid", {"Fever": True, "Cough": True})
    p_all = net.query("Covid", {"Fever": True, "Cough": True, "LossOfTaste": True})

    print(f"P(Covid) = {p_prior:.3f}")
    print(f"P(Covid | Fever, Cough) = {p_fever_cough:.3f}")
    print(f"P(Covid | Fever, Cough, LossOfTaste) = {p_all:.3f}")
    print("\nThis shows how the probability changes as more evidence is added.")

# Task 4: Bayesian Networks

This task implements a small Bayesian network from scratch. The example is a medical diagnosis network with Flu, Covid, Fever, Cough, and LossOfTaste.

The program uses full enumeration. That means it tries all possible hidden variable values and adds up the probabilities. This is fine here because the network is small.

## Files

| File | Purpose |
|------|---------|
| `bayesian_net.py` | Bayesian node/network classes and inference code |
| `demo.py` | Runs example queries with different symptom evidence |

## Example questions

- What is P(Covid) before seeing any symptoms?
- What is P(Covid | Fever and Cough)?
- What changes if LossOfTaste is also true?
- What is the most likely full explanation for the evidence?

## Run

```bash
cd 4_bayesian_networks
python demo.py
```

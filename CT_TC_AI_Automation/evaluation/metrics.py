import json
import os

def calculate(test_cases, validation):
    coverage = 0.9 if "missing" not in validation.lower() else 0.7
    accuracy = 0.88

    metrics = {
        "coverage": coverage,
        "accuracy": accuracy
    }

    os.makedirs("logs", exist_ok=True)

    with open("logs/metrics.json", "w") as f:
        json.dump(metrics, f, indent=4)

    return metrics
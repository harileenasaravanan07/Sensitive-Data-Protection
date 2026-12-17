
import json
import sys
from pathlib import Path

# Project root is two folders above this file
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from core.detector import scan_text
from metrics import calculate_metrics


def evaluate_detector():
    dataset_path = Path(__file__).parent / "test_cases.json"

    with open(dataset_path, "r", encoding="utf-8") as file:
        test_cases = json.load(file)

    tp = fp = fn = tn = 0

    for case in test_cases:
        expected = set(case["expected"])
        results = scan_text(case["text"])

        detected = {
            category
            for category, values in results.items()
            if values
        }
        if expected != detected:
           print("\nMISMATCH FOUND")
           print("Input:", case["text"])
           print("Expected:", expected)
           print("Detected:", detected)

        if expected:
            if detected == expected:
                tp += 1
            else:
                fp += len(detected - expected)
                fn += len(expected - detected)
                if detected & expected:
                    tp += 1
        else:
            if detected:
                fp += len(detected)
            else:
                tn += 1

    metrics = calculate_metrics(tp, fp, fn, tn)

    print("\nSENSITIVE DATA DETECTION EVALUATION")
    print("-----------------------------------")
    print("Total test cases:", len(test_cases))
    print("True Positives:", tp)
    print("False Positives:", fp)
    print("False Negatives:", fn)
    print("True Negatives:", tn)

    print("\nEvaluation Metrics")
    print("------------------")

    for name, value in metrics.items():
        print(f"{name}: {value}")


if __name__ == "__main__":
    evaluate_detector()

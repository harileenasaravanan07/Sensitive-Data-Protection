
def calculate_metrics(true_positive, false_positive, false_negative, true_negative):
    precision = (
        true_positive / (true_positive + false_positive)
        if true_positive + false_positive else 0
    )

    recall = (
        true_positive / (true_positive + false_negative)
        if true_positive + false_negative else 0
    )

    f1_score = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    false_positive_rate = (
        false_positive / (false_positive + true_negative)
        if false_positive + true_negative else 0
    )

    return {
        "Precision": round(precision, 4),
        "Recall": round(recall, 4),
        "F1 Score": round(f1_score, 4),
        "False Positive Rate": round(false_positive_rate, 4)
    }


def calculate_masking_effectiveness(original_values, masked_values):
    if not original_values:
        return 0

    successfully_masked = sum(
        1 for original, masked in zip(original_values, masked_values)
        if original != masked and original not in masked
    )

    return round(
        (successfully_masked / len(original_values)) * 100, 2
    )


if __name__ == "__main__":
    results = calculate_metrics(80, 10, 20, 90)

    print("Evaluation Results")
    print("------------------")

    for metric, value in results.items():
        print(f"{metric}: {value}")

    original = ["demo@example.com", "9876543210"]
    masked = ["d***@example.com", "XXXXXX3210"]

    print("\nMasking Effectiveness:")
    print(f"{calculate_masking_effectiveness(original, masked)}%")


import pandas as pd

# Load the skill evaluation dataset
data = pd.read_csv("tests/skill_evaluation.csv")

total_tp = 0
total_fp = 0
total_fn = 0

for index, row in data.iterrows():

    expected = set(
        skill.strip().lower()
        for skill in str(row["Expected_Skills"]).split(";")
    )

    extracted = set(
        skill.strip().lower()
        for skill in str(row["Extracted_Skills"]).split(";")
    )

    true_positives = len(expected & extracted)
    false_positives = len(extracted - expected)
    false_negatives = len(expected - extracted)

    precision = (
        true_positives / (true_positives + false_positives)
        if true_positives + false_positives > 0 else 0
    )

    recall = (
        true_positives / (true_positives + false_negatives)
        if true_positives + false_negatives > 0 else 0
    )

    f1_score = (
        2 * precision * recall / (precision + recall)
        if precision + recall > 0 else 0
    )

    total_tp += true_positives
    total_fp += false_positives
    total_fn += false_negatives

    print("\nResume:", row["Resume_ID"])
    print("True Positives:", true_positives)
    print("False Positives:", false_positives)
    print("False Negatives:", false_negatives)
    print("Precision:", round(precision * 100, 2), "%")
    print("Recall:", round(recall * 100, 2), "%")
    print("F1 Score:", round(f1_score * 100, 2), "%")


# Overall evaluation
overall_precision = (
    total_tp / (total_tp + total_fp)
    if total_tp + total_fp > 0 else 0
)

overall_recall = (
    total_tp / (total_tp + total_fn)
    if total_tp + total_fn > 0 else 0
)

overall_f1 = (
    2 * overall_precision * overall_recall /
    (overall_precision + overall_recall)
    if overall_precision + overall_recall > 0 else 0
)

print("\n========== OVERALL SKILL EVALUATION ==========")
print("Precision:", round(overall_precision * 100, 2), "%")
print("Recall:", round(overall_recall * 100, 2), "%")
print("F1 Score:", round(overall_f1 * 100, 2), "%")

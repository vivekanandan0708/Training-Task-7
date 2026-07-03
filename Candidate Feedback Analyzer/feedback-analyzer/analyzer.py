import os
from datetime import datetime

INPUT_FILE = "feedback.txt"
OUTPUT_DIR = "reports"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "report.txt")


def classify_feedback(text):
    text = text.lower()

    positive_words = ["good", "excellent", "great", "strong", "positive", "improving"]
    negative_words = ["poor", "bad", "weak", "worst", "negative", "slow"]

    pos_count = sum(text.count(word) for word in positive_words)
    neg_count = sum(text.count(word) for word in negative_words)

    if pos_count > neg_count:
        return "Positive"
    elif neg_count > pos_count:
        return "Negative"
    else:
        return "Neutral"


def analyze_feedback():
    results = []
    summary = {
        "Positive": 0,
        "Negative": 0,
        "Neutral": 0,
        "Invalid": 0
    }

    if not os.path.exists(INPUT_FILE):
        print(f"❌ Input file '{INPUT_FILE}' not found.")
        return

    with open(INPUT_FILE, "r") as file:
        lines = file.readlines()

    for line in lines:
        line = line.strip()

        # Handle invalid data
        if "," not in line:
            summary["Invalid"] += 1
            results.append(f"INVALID ENTRY: {line}")
            continue

        try:
            name, feedback = line.split(",", 1)
            name = name.strip()
            feedback = feedback.strip()

            category = classify_feedback(feedback)
            summary[category] += 1

            results.append(f"{name}: {category} -> {feedback}")

        except Exception as e:
            summary["Invalid"] += 1
            results.append(f"ERROR processing line: {line}")

    return results, summary


def save_report(results, summary):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with open(OUTPUT_FILE, "w") as file:
        file.write("=== Candidate Feedback Report ===\n")
        file.write(f"Generated On: {datetime.now()}\n\n")

        file.write("--- Detailed Results ---\n")
        for r in results:
            file.write(r + "\n")

        file.write("\n--- Summary ---\n")
        for k, v in summary.items():
            file.write(f"{k}: {v}\n")

    print(f"\n✅ Report saved at: {OUTPUT_FILE}")


def display_summary(summary):
    print("\n===== FEEDBACK SUMMARY =====")
    for k, v in summary.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    print("🔍 Starting Candidate Feedback Analysis...\n")

    results, summary = analyze_feedback()

    display_summary(summary)
    save_report(results, summary)

    print("\n✅ Analysis Completed Successfully!")
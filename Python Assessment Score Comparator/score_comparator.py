# score_comparator.py

def calculate_average(scores):
    return sum(scores) / len(scores) if scores else 0


def find_highest(scores):
    return max(scores) if scores else None


def find_lowest(scores):
    return min(scores) if scores else None


def display_summary(student_scores):
    print("\n========== SCORE COMPARISON REPORT ==========\n")

    all_scores = []

    for student, scores in student_scores.items():
        highest = find_highest(scores)
        lowest = find_lowest(scores)
        average = calculate_average(scores)

        all_scores.extend(scores)

        print(f"Student: {student}")
        print(f"  Scores  : {scores}")
        print(f"  Highest : {highest}")
        print(f"  Lowest  : {lowest}")
        print(f"  Average : {average:.2f}")
        print("------------------------------------------")

    print("\n========== OVERALL ANALYSIS ==========")
    print(f"Overall Highest Score : {find_highest(all_scores)}")
    print(f"Overall Lowest Score  : {find_lowest(all_scores)}")
    print(f"Overall Average Score : {calculate_average(all_scores):.2f}")
    print("======================================\n")


def main():
    print("=== Candidate Assessment Score Comparator ===\n")

    student_scores = {}

    n = int(input("Enter number of students: "))

    for i in range(n):
        name = input(f"\nEnter student {i+1} name: ")

        marks_input = input("Enter scores separated by space (e.g. 80 90 75): ")
        scores = list(map(int, marks_input.split()))

        student_scores[name] = scores

    display_summary(student_scores)


if __name__ == "__main__":
    main()
def calculate_average(scores):
    total = 0

    for score in scores:
        total = total + score

    return total / len(scores)

student_scores = ["80", "90", "70", "100"]
result = calculate_average(student_scores)

print("Student average is:", result)

def count_passing_students(scores, passing_mark):
    passed_count = 0
    failed_count = 0

    for score in scores:
        if score > passing_mark:
            passed_count = passed_count + 1
        else:
            failed_count = failed_count + 1

    return passed_count, failed_count


def main():
    student_scores = [50, 60, 75, 80, 90, 40]
    passing_grade = 60

    passed, failed = count_passing_students(student_scores, passing_grade)
    print("Passed:", passed)
    print("Failed:", failed)


main()

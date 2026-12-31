# Fix Validation Report

All five corrected programs were tested. The following sections document the test commands, inputs, expected outputs, actual outputs, and validation results.

## Bug 1 – bug1_fixed.py

**Test Case 1:**
- Input: [10, 20, 30, 40, 50], n = 3
- Test Command: python3 bug_fixes/bug1_fixed.py
- Expected Output: [30, 40, 50]
- Actual Output: [30, 40, 50]
- Validation: ✔ PASS – The function returned the last three items correctly.

## Bug 2 – bug2_fixed.py

**Test Case 1:**
- Input: [10, 20, 30]
- Test Command: python3 -c "from bug_fixes.bug2_fixed import calculate_average; print(calculate_average([10,20,30]))"
- Expected Output: 20.0
- Actual Output: 20.0
- Validation: ✔ PASS – The average was calculated correctly.

**Test Case 2:**
- Input: []
- Test Command: python3 -c "from bug_fixes.bug2_fixed import calculate_average; calculate_average([])"
- Expected Output: ValueError
- Actual Output: ValueError: Cannot calculate the average of an empty list
- Validation: ✔ PASS – The function handled an empty list without a ZeroDivisionError.

## Bug 3 – bug3_fixed.js

**Test Case 1:**
- Input: price = 100, discountPercent = 20
- Test Command: node bug_fixes/bug3_fixed.js
- Expected Output: Final price: 80
- Actual Output: Final price: 80
- Validation: ✔ PASS – The discount was subtracted from the original price correctly.

## Bug 4 – bug4_fixed.js

**Test Case 1:**
- Input: [10, 20, 30]
- Test Command: node bug_fixes/bug4_fixed.js
- Expected Output: Total price: 60
- Actual Output: Total price: 60
- Validation: ✔ PASS – The program performed numerical addition correctly.

## Bug 5 – bug5_fixed.c

**Test Case 1:**
- Input: number = 5
- Test Command: gcc bug_fixes/bug5_fixed.c -o bug_fixes/bug5_test && ./bug_fixes/bug5_test
- Expected Output: Square: 25
- Actual Output: Square: 25
- Compilation Result: Successful
- Validation: ✔ PASS – The program compiled and executed successfully.

## Final Validation Summary

- Bug 1: ✔ PASS
- Bug 2: ✔ PASS
- Bug 3: ✔ PASS
- Bug 4: ✔ PASS
- Bug 5: ✔ PASS

All five corrected code files passed their documented test cases.

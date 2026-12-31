# Structured Bug Reports

## Bug Report – bug1.py

- **File Name:** bug1.py
- **Summary:** The function did not return the correct last n elements of a list because of an off-by-one error.
- **Root Cause:** The starting index was calculated correctly, but `start + 1` skipped the first requested element.
- **Resolution:**
  - **AI Suggestion:** Remove the unnecessary `+ 1` from the slicing operation.
  - **Manual Edit:** Updated the return statement to use `items[start:]`.
- **Lessons Learned:** List slicing requires careful index calculations. Testing with different list sizes helps identify off-by-one errors.

## Bug Report – bug2.py

- **File Name:** bug2.py
- **Summary:** The average calculation failed when the input list was empty.
- **Root Cause:** The function attempted to divide the sum by the number of elements, which was zero for an empty list.
- **Resolution:**
  - **AI Suggestion:** Check whether the list is empty before performing the division.
  - **Manual Edit:** Added handling for empty input to prevent division by zero.
- **Lessons Learned:** Always validate input data before performing mathematical operations. Empty collections are important edge cases.

## Bug Report – bug3.js

- **File Name:** bug3.js
- **Summary:** The discount calculation produced an incorrect final price.
- **Root Cause:** The discount amount was added to the original price instead of being subtracted.
- **Resolution:**
  - **AI Suggestion:** Subtract the discount amount from the original price.
  - **Manual Edit:** Corrected the calculation to apply the discount properly.
- **Lessons Learned:** Mathematical operators can significantly change program behavior. Test calculations with known expected results.

## Bug Report – bug4.js

- **File Name:** bug4.js
- **Summary:** The program calculated an incorrect total because values were treated as strings.
- **Root Cause:** The addition operator performed string concatenation instead of numeric addition.
- **Resolution:**
  - **AI Suggestion:** Convert string values into numbers before calculating the total.
  - **Manual Edit:** Updated the calculation to use numeric values instead of string concatenation.
- **Lessons Learned:** JavaScript allows implicit type conversion, which can cause unexpected results. Explicit type conversion improves reliability.

## Bug Report – bug5.c

- **File Name:** bug5.c
- **Summary:** The C program contained a syntax error and could not compile.
- **Root Cause:** A semicolon was missing after the variable declaration and multiplication expression.
- **Resolution:**
  - **AI Suggestion:** Add the missing semicolon at the end of the statement.
  - **Manual Edit:** Added the missing semicolon to correct the syntax.
- **Lessons Learned:** C requires semicolons at the end of statements. Careful syntax checking helps prevent compilation errors.

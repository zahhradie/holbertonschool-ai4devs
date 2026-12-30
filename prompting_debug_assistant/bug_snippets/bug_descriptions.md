# Buggy Code Snippets

## Bug 1 - bug1.py

**Intended Behavior:** The function should return the last requested number of items from a list.

**Issue Type:** Off-by-one error.

**Notes:** The starting index is calculated incorrectly, causing the function to skip an extra item.

## Bug 2 - bug2.py

**Intended Behavior:** The function should calculate and return the average of a list of numbers.

**Issue Type:** Runtime exception.

**Notes:** The function attempts to divide by zero when the list is empty.

## Bug 3 - bug3.js

**Intended Behavior:** The function should calculate the final price after applying a discount.

**Issue Type:** Logical error.

**Notes:** The discount amount is added to the original price instead of being subtracted.

## Bug 4 - bug4.js

**Intended Behavior:** The function should calculate the sum of all prices in an array.

**Issue Type:** Data type misuse.

**Notes:** The total is initialized as a string, causing string concatenation instead of numeric addition.

## Bug 5 - bug5.c

**Intended Behavior:** The function should calculate and return the square of an integer.

**Issue Type:** Syntax error.

**Notes:** A semicolon is missing after the multiplication statement.

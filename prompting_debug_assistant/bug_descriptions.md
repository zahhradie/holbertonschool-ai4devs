## Bug 1 – bug1.py
**Intended Behavior**: Return the largest number from a list of integers.
**Issue Type**: Syntax error.
**Notes**: Missing colon (`:`) at the end of the `for` loop causes a `SyntaxError`.

## Bug 2 – bug2.cpp
**Intended Behavior**: Print the last `n` elements of an integer array.
**Issue Type**: Off-by-one / loop logic error.
**Notes**: Loop uses `i <= size` instead of `i < size`, reading out of bounds.

## Bug 3 – bug3.cpp
**Intended Behavior**: Calculate the numeric sum of three grade values.
**Issue Type**: Misuse of data types.
**Notes**: Grades are stored as `string` values and concatenated instead of summed as integers.

## Bug 4 – bug4.py
**Intended Behavior**: Return the last `n` items of a list in their original order.
**Issue Type**: Off-by-one / loop logic error.
**Notes**: `start_index` adds `+ 1`, skipping the first expected element and failing when `n == len(items)`.

## Bug 5 – bug5.py
**Intended Behavior**: Calculate the numeric average of scores in a list.
**Issue Type**: Misuse of data types.
**Notes**: List elements are strings (`"80"`, `"90"`, `"70"`, `"100"`) instead of integers, causing a `TypeError` during addition.

## Bug 6 – bug6.js
**Intended Behavior**: Calculate the average of numeric scores and handle an empty array without crashing.
**Issue Type**: Runtime exception.
**Notes**: Passing an empty array triggers an unhandled `Error` (runtime exception) instead of returning `0` or `null`.

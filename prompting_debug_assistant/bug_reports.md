# Bug Reports

## Bug Report – bug1.py
- **Summary**: Off-by-one error in list slicing; one item was missing from the result.
- **Root Cause**: `items[start + 1:]` skipped the first expected item.
- **Before**: `return items[start + 1:]`
- **After**: `return items[-n:]`
- **Resolution (AI-generated)**: Used a negative slice, which also handles `n` larger than the list.
- **Manual Edits**: None beyond applying the AI suggestion.
- **Lesson Learned**: Test edge cases such as `n` equal to or larger than the list length.

## Bug Report – bug2.py
- **Summary**: The program crashed when averaging an empty list.
- **Root Cause**: `len(numbers)` was 0, causing `ZeroDivisionError`.
- **Before**: `average = total / count` with no check
- **After**: `if not numbers: raise ValueError(...)`
- **Resolution (AI-generated)**: Added an empty-list check with a clear error message.
- **Additional Change**: `main()` catches the `ValueError`, so the script exits cleanly.
- **Lesson Learned**: Validate input before dividing.

## Bug Report – bug3.js
- **Summary**: The discount increased the price.
- **Root Cause**: The discount was added instead of subtracted.
- **Before**: `const finalPrice = price + discount;`
- **After**: `const finalPrice = price - discount;`
- **Resolution (AI-generated)**: Replaced `+` with `-`.
- **Manual Edits**: None.
- **Lesson Learned**: Code can run without errors and still give wrong results, so compare output with expected values.

## Bug Report – bug4.js
- **Summary**: Prices were joined as text instead of summed.
- **Root Cause**: `total` was initialized as the string `"0"`.
- **Before**: `let total = "0";`
- **After**: `let total = 0;`
- **Resolution (AI-generated)**: Initialized `total` as a number.
- **Manual Edits**: None.
- **Lesson Learned**: Check variable types, because JavaScript converts them silently.

## Bug Report – bug5.c
- **Summary**: The program did not compile.
- **Root Cause**: A semicolon was missing after the multiplication.
- **Before**: `int result = number * number`
- **After**: `int result = number * number;`
- **Resolution (AI-generated)**: Added the semicolon.
- **Manual Edits**: None.
- **Lesson Learned**: Read compiler errors carefully; they often point to the line at or just after the mistake.

# AI Debugging Log

## Bug 1 – bug1.py

**AI Diagnosis:**
The function adds 1 to the starting index, causing it to skip the first requested item.

**Suggested Fix:**
Change `return items[start + 1:]` to `return items[-n:]`.

**Alternative Fixes Tested:**
`return items[start:]` works for n = 3 but returns `[40, 50]` for n = 7.

**Outcome:**
`items[-n:]` returned `[30, 40, 50]` for n = 3 and the whole list for n = 7.

---

## Bug 2 – bug2.py

**AI Diagnosis:**
An empty list has a length of zero. Dividing by zero causes a ZeroDivisionError.

**Suggested Fix:**
Check whether the list is empty before calculating the average.

    def calculate_average(numbers):
        if not numbers:
            raise ValueError("Cannot calculate the average of an empty list")
        total = sum(numbers)
        count = len(numbers)
        return total / count

**Alternative Fixes Tested:** None.

**Outcome:**
The function raised the expected ValueError when given an empty list.

---

## Bug 3 – bug3.js

**AI Diagnosis:**
The discount is added to the price instead of being subtracted.

**Suggested Fix:**
Change `const finalPrice = price + discount;` to `const finalPrice = price - discount;`.

**Alternative Fixes Tested:** None.

**Outcome:**
The function returned 80 for a price of 100 and a 20% discount.

---

## Bug 4 – bug4.js

**AI Diagnosis:**
The total variable is initialized as a string, causing string concatenation instead of numerical addition.

**Suggested Fix:**
Change `let total = "0";` to `let total = 0;`.

**Alternative Fixes Tested:** None.

**Outcome:**
The function returned 60 for the input `[10, 20, 30]`.

---

## Bug 5 – bug5.c

**AI Diagnosis:**
The multiplication statement is missing a semicolon, causing a compilation error.

**Suggested Fix:**
Change `int result = number * number` to `int result = number * number;`.

**Alternative Fixes Tested:** None.

**Outcome:**
The program compiled successfully with GCC and printed `Square: 25`.

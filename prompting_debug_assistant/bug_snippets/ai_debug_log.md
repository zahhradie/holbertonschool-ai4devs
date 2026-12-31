# AI Debug Log

**AI assistant**: Claude

## Bug 1 – bug1.py
**AI Diagnosis**: `start = len(items) - n` is already the correct index. The extra `+ 1` in `items[start + 1:]` skips one element, so `n = 3` returns `[40, 50]`.
**Suggested Fix**: Change to `return items[-n:]` (`n <= 0` is already handled).
**Alternative Fixes Tested**:
- `items[start:]`: works for n up to the list length, but fails for n = 7 (returns `[40, 50]`).
- `items[max(start, 0):]`: works.
**Result**: `items[-n:]` works for n = 1, 3, 5 and 7.
  
## Bug 2 – bug2.py
**AI Diagnosis**: `main()` passes an empty list, so `count` is 0 and `total / count` raises `ZeroDivisionError`.
**Suggested Fix**: Add `if not numbers: return 0.0` at the start of `calculate_average`.
**Alternative Fixes Tested**: `try/except ZeroDivisionError` returning `0.0` also works.
**Result**: Both return `0.0` for `[]` and `3.0` for `[2, 4]`.

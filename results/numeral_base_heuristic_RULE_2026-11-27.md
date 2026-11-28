# Heuristic base rule (EXPLORATORY, not the registered P23c test)
Written before any language was coded.
Input: data/numerals/numerals/cldf/forms.csv, parameters 10, 20, 100; skip Loan=true.
Rule:
1. If form(20) contains form(10) as a substring, base = 20.
2. Else if form(100) contains form(10) as a substring, base = 10.
3. Else base = unclear.
Check: languages whose base is known (see KNOWN in script). Report failure rate.
Output is exploratory and does not count toward the test.

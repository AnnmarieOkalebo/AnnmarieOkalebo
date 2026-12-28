# Workforce turnover and staffing

The [Workforce Intelligence investigation](https://annmarie-okalebo.pages.dev/#workforce) asks how much hiring went towards preserving staffing levels. A small net change can conceal substantial movement.

## Reproduce the analysis

Download the repository, extract it and run `python3 verify.py` from the directory containing [verify.py](./verify.py). On Windows, use `py verify.py`. The script uses the Python standard library and an in-memory SQLite database. It makes no network requests.

[Employees.csv](./Employees.csv) contains five fields from the cleaned synthetic workforce project. Each of the 240 rows represents a unique fictional employee. [Expected.csv](./Expected.csv) contains the original project benchmarks. The [SQL query](./turnover.sql) calculates results from the employee file alone. The verification script compares the results with the benchmarks for six departments and the whole organisation across three years.

## Counting rules

Each window runs from 1 January through 30 November. December activity falls outside the comparison, so the next opening headcount can differ from the preceding November close.

Opening staff were hired before 1 January and had no earlier departure. Closing staff were hired by 30 November and had no departure on or before that date. A blank departure date means no recorded departure. Only records marked Yes on departure count as voluntary exits. Unknown status remains separate from a recorded No.

Turnover is departures divided by the mean of opening and closing headcount. A zero denominator gives a missing rate. Company turnover uses combined counts. The script compares unrounded rates to an absolute tolerance of 0.000000000001 and checks that opening staff plus hires less departures equals closing staff.

## What management should investigate

In 2026, 173 opening employees plus 35 hires less 39 departures left 169. Customer Support lost 11 people against an average staff of 32 (34.4%). Operations lost 12 against 49.5 (24.2%). The largest proportional loss and the largest absolute loss call for different responses.

I would ask Customer Support which departures were avoidable and Operations which positions still need cover. Counts alone cannot identify replacement hires or explain why employees left. Matching approved vacancies to hires and exit records would support a cost comparison between recruitment and retention.

The SQL and Python reproduction was prepared with AI assistance for this portfolio.

"""Reproduce the workforce analysis using Python 3 and SQLite."""
import csv
import math
from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parent

def records(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as source:
        return list(csv.reader(source))[1:]

def verify():
    db = sqlite3.connect(":memory:")
    db.execute("""CREATE TABLE employees (
        employee_id TEXT PRIMARY KEY, department TEXT, hire_date TEXT,
        last_working_date TEXT, voluntary_exit TEXT)""")
    data = records("Employees.csv")
    if len(data) != 240:
        raise ValueError("Expected 240 synthetic employees")
    db.executemany("INSERT INTO employees VALUES (?, ?, ?, ?, ?)",
                   [[value or None for value in row] for row in data])
    rows = db.execute((ROOT / "turnover.sql").read_text()).fetchall()
    expected = {(int(r[0]), r[1]): r[2:] for r in records("Expected.csv")}
    if len(rows) != 21 or set(r[:2] for r in rows) != set(expected):
        raise ValueError("Period or department mismatch")
    for row in rows:
        ref = expected[row[:2]]
        if row[-1] != 0 or len(ref) != len(row[2:]) or any(
            not math.isclose(x, float(y), abs_tol=1e-12, rel_tol=0)
            for x, y in zip(row[2:], ref)
        ):
            raise ValueError((row, ref))
        if row[1] == "TOTAL":
            print(f"{row[0]} | {row[2]} opening | {row[3]} hires | "
                  f"{row[4]} departures | {row[5]} closing | {row[7]:.1%} turnover")
    db.close()
    print("All 21 comparisons passed and all headcounts reconcile.")

if __name__ == "__main__":
    verify()

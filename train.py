import numpy as np
import pandas as pd
from pathlib import Path

DATA = Path("data")
SEED = 42


def read(name):
    return pd.read_csv(DATA / f"{name}.csv")


def unique(ids):
    if ids.empty or ids.isna().any() or not ids.is_unique:
        raise ValueError("Expected unique nonempty keys")


def finite(values):
    if not np.isfinite(values).all():
        raise ValueError("Nonfinite result")
import sqlite3

STATUS = {"Success", "Partial Failure", "Failure", "Prelaunch Failure"}


def load_missions():
    frame = read("space_missions")
    if set(frame.MissionStatus) != STATUS:
        raise ValueError("Check outcome labels")
    return frame


def parse_dates(frame):
    dates = pd.to_datetime(frame.Date, format="%Y-%m-%d")
    if dates.isna().any():
        raise ValueError("Missing launch date")
    return dates.dt.year


def assign_decades(year):
    return year // 10 * 10


def mark_success(frame):
    return frame.MissionStatus.eq("Success").astype(int)


def prepare_table(frame):
    year = parse_dates(frame)
    return frame.assign(year=year, decade=assign_decades(year), ok=mark_success(frame))


def open_database(frame):
    db = sqlite3.connect(":memory:")
    frame.to_sql("missions", db, index=False)
    return db


def summarize_decades(db):
    return pd.read_sql_query("""
        SELECT decade, COUNT(*) AS missions, SUM(ok) AS successes,
               ROUND(AVG(ok)*100, 2) AS success_pct, COUNT(Price) AS priced
        FROM missions GROUP BY decade ORDER BY decade
    """, db)


def compare_operators(db):
    return pd.read_sql_query("""
        SELECT Company, COUNT(*) AS missions, SUM(ok) AS successes,
               ROUND(AVG(ok)*100, 2) AS success_pct
        FROM missions GROUP BY Company HAVING COUNT(*) >= 100
        ORDER BY missions DESC, Company
    """, db)


def bar(percent):
    return "█" * round(percent / 5)


def format_period(row):
    return f"| {int(row.decade)}s | {int(row.missions)} | {row.success_pct:.1f}% | {bar(row.success_pct)} |"


def build_chart(periods):
    lines = ["# Spaceflight reliability", "", "1957–July 2022 · Each block represents five percentage points.",
             "", "| Decade | Missions | Success | Share |", "|---|---:|---:|---|"]
    return lines + [format_period(r) for r in periods.itertuples()]


def describe_leader(operators):
    first = operators.iloc[0]
    return f"{first.Company} logged the most missions ({first.missions}), with {first.success_pct}% successful."


def write_report(periods, operators):
    lines = build_chart(periods)
    lines.extend(["", describe_leader(operators), "",
                  "The first and last decades have partial coverage. Only full successes count."])
    Path("report.md").write_text(chr(10).join(lines) + chr(10))


def main():
    db = open_database(prepare_table(load_missions()))
    periods = summarize_decades(db)
    operators = compare_operators(db)
    db.close()
    periods.to_csv("periods.csv", index=False)
    operators.to_csv("scores.csv", index=False)
    write_report(periods, operators)


if __name__ == "__main__":
    main()

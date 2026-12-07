"""Summarize human-scored model responses for Team 8's class project.

The scoring columns are intentionally completed by the research team. The
script summarizes recorded judgments; it does not claim that a response is
correct merely because it contains matching words.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = {
    "question_id",
    "model",
    "condition",
    "correctness",
    "completeness",
    "unsupported_claims",
    "grounding",
    "uncertainty",
}


def load_responses(path: Path) -> pd.DataFrame:
    frame = pd.read_csv(path)
    missing = REQUIRED_COLUMNS.difference(frame.columns)
    if missing:
        names = ", ".join(sorted(missing))
        raise ValueError(f"Missing required columns: {names}")
    return frame


def summarize(frame: pd.DataFrame) -> pd.DataFrame:
    """Return counts and percentages for each model and prompt condition."""
    group_columns = ["model", "condition"]
    rows = []
    for keys, group in frame.groupby(group_columns, dropna=False):
        model, condition = keys
        total = len(group)
        row = {"model": model, "condition": condition, "responses": total}
        for column in [
            "correctness",
            "completeness",
            "unsupported_claims",
            "grounding",
            "uncertainty",
        ]:
            values = group[column].fillna("").astype(str).str.strip().str.lower()
            nonblank = values[values != ""]
            row[f"{column}_recorded"] = len(nonblank)
            row[f"{column}_positive_percent"] = (
                round((nonblank.isin(["yes", "correct", "complete", "grounded", "high"]).mean() * 100), 2)
                if len(nonblank)
                else None
            )
        rows.append(row)
    return pd.DataFrame(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="CSV containing model responses and human scores")
    parser.add_argument("--output", type=Path, help="Optional CSV path for the summary")
    args = parser.parse_args()

    frame = load_responses(args.input)
    summary = summarize(frame)
    print(summary.to_string(index=False))
    if args.output:
        summary.to_csv(args.output, index=False)
        print(f"\nSaved summary to {args.output}")


if __name__ == "__main__":
    main()

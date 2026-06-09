import pandas as pd
from backend.utils.file_parser import parse_to_dataframe


def reconcile(orders_bytes: bytes, orders_filename: str,
              payments_bytes: bytes, payments_filename: str) -> dict:
    """
    Match orders vs payments and return reconciliation summary.
    Flags each order as: Matched, Mismatched, or Unmatched.
    """

    # Step 1: Load both files into DataFrames
    orders_df   = parse_to_dataframe(orders_bytes, orders_filename)
    payments_df = parse_to_dataframe(payments_bytes, payments_filename)

    # Step 2: Normalize column names (strip spaces, lowercase)
    orders_df.columns   = [c.strip().lower() for c in orders_df.columns]
    payments_df.columns = [c.strip().lower() for c in payments_df.columns]

    # Step 3: Rename payment amount column to avoid clash after merge
    payments_df = payments_df.rename(columns={"amount": "paid_amount"})

    # Step 4: Merge orders with payments on order_id (LEFT join)
    merged = orders_df.merge(payments_df[["order_id", "paid_amount"]],
                              on="order_id", how="left")

    # Step 5: Tag each row with a status
    merged["status"] = merged.apply(tag_status, axis=1)

    # Step 6: Calculate summary KPIs
    total       = len(merged)
    matched     = len(merged[merged["status"] == "Matched"])
    mismatched  = len(merged[merged["status"] == "Mismatched"])
    unmatched   = len(merged[merged["status"] == "Unmatched"])
    match_rate  = round((matched / total) * 100, 2) if total > 0 else 0

    # Step 7: Calculate total ₹ gap
    merged["gap"] = merged.apply(calculate_gap, axis=1)
    total_gap     = round(merged["gap"].sum(), 2)

    # Step 8: Build mismatch detail list (only problem rows)
    problem_rows = merged[merged["status"] != "Matched"].copy()
    problem_rows["paid_amount"] = problem_rows["paid_amount"].fillna(0)
    mismatch_list = problem_rows[[
        "order_id", "amount", "paid_amount", "gap", "status"
    ]].to_dict(orient="records")

    # Step 9: Return full result
    return {
        "total_orders":    total,
        "matched":         matched,
        "mismatched":      mismatched,
        "unmatched":       unmatched,
        "match_rate":      match_rate,
        "total_gap_inr":   total_gap,
        "mismatch_list":   mismatch_list,
        "status_counts": {
            "Matched":    matched,
            "Mismatched": mismatched,
            "Unmatched":  unmatched
        }
    }


def tag_status(row) -> str:
    """
    Tag each order row with its reconciliation status.
    """
    # No payment found at all
    if pd.isna(row.get("paid_amount")):
        return "Unmatched"

    # Payment found but amount is different
    if float(row["amount"]) != float(row["paid_amount"]):
        return "Mismatched"

    # Perfect match
    return "Matched"


def calculate_gap(row) -> float:
    """
    Calculate the ₹ gap between order amount and paid amount.
    """
    if pd.isna(row.get("paid_amount")):
        return float(row["amount"])   # full amount is the gap
    return abs(float(row["amount"]) - float(row["paid_amount"]))

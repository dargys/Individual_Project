"""Prepare the historical demo using the notebook's final model settings."""

from io import BytesIO
from pathlib import Path
from urllib.request import urlopen

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


SOURCE_URL = "https://archive.ics.uci.edu/static/public/350/data.csv"
MONTHS = ["april", "may", "june", "july", "august", "september"]
COLUMN_NAMES = {
    "ID": "customer_id",
    "X1": "credit_limit",
    "X2": "sex",
    "X3": "education",
    "X4": "marital_status",
    "X5": "age",
    "X6": "repayment_status_september",
    "X7": "repayment_status_august",
    "X8": "repayment_status_july",
    "X9": "repayment_status_june",
    "X10": "repayment_status_may",
    "X11": "repayment_status_april",
    "X12": "bill_amount_september",
    "X13": "bill_amount_august",
    "X14": "bill_amount_july",
    "X15": "bill_amount_june",
    "X16": "bill_amount_may",
    "X17": "bill_amount_april",
    "X18": "payment_amount_september",
    "X19": "payment_amount_august",
    "X20": "payment_amount_july",
    "X21": "payment_amount_june",
    "X22": "payment_amount_may",
    "X23": "payment_amount_april",
    "Y": "default_next_month",
}


def prepare_demo(source_path: Path):
    """Return review data, a ranking, and outcomes for historical evaluation."""
    if source_path.is_file():
        source = pd.read_csv(source_path)
        source_location = "Local UCI CSV"
    else:
        # Hosted copies can read the same official source without saving a CSV.
        with urlopen(SOURCE_URL, timeout=30) as response:
            source = pd.read_csv(BytesIO(response.read()))
        source_location = "Official UCI CSV"

    if set(source.columns) != set(COLUMN_NAMES):
        raise ValueError("The source must contain the original UCI ID, X1–X23 and Y columns.")
    data = source.rename(columns=COLUMN_NAMES)
    if len(data) != 30000 or not data["customer_id"].is_unique:
        raise ValueError("Expected 30,000 customers with unique IDs in the UCI source.")
    if data.isna().any().any() or not data["default_next_month"].isin([0, 1]).all():
        raise ValueError("The source contains missing values or unexpected outcomes.")

    train, test = train_test_split(
        data, test_size=0.20, stratify=data["default_next_month"], random_state=42
    )

    # Preserve the notebook's feature order, from September back to April.
    reverse_months = list(reversed(MONTHS))
    status_columns = []
    numeric_columns = ["credit_limit"]
    for month in reverse_months:
        status_columns.append(f"repayment_status_{month}")
    for month in reverse_months:
        numeric_columns.append(f"bill_amount_{month}")
    for month in reverse_months:
        numeric_columns.append(f"payment_amount_{month}")

    preparation = ColumnTransformer([
        ("numeric", "passthrough", numeric_columns),
        ("categories", OneHotEncoder(handle_unknown="ignore", sparse_output=False), status_columns),
    ])
    model = Pipeline([
        ("preprocess", preparation),
        ("model", RandomForestClassifier(
            n_estimators=200, min_samples_leaf=5, random_state=42, n_jobs=2
        )),
    ])
    financial_columns = numeric_columns + status_columns
    model.fit(train[financial_columns], train["default_next_month"])
    scores = model.predict_proba(test[financial_columns])[:, 1]

    # The review view receives past financial history and risk scores only.
    review_columns = ["customer_id"] + financial_columns
    portfolio = test[review_columns].copy()
    ranking = test[["customer_id"]].copy()
    ranking["risk_score"] = scores
    ranking = ranking.sort_values(
        ["risk_score", "customer_id"], ascending=[False, True]
    ).reset_index(drop=True)
    ranking.insert(0, "priority", range(1, len(ranking) + 1))

    # Keep outcomes separate from the customer-review tables.
    actual_by_id = test.set_index("customer_id")["default_next_month"]
    evaluation_data = {
        "ranked_outcomes": actual_by_id.loc[ranking["customer_id"]].to_numpy(),
        "test_outcomes": test["default_next_month"].to_numpy(),
        "total_defaults": int(test["default_next_month"].sum()),
        "test_customers": len(test),
        "source_location": source_location,
    }
    return portfolio, ranking, evaluation_data


def evaluate_capacity(evaluation_data, capacity):
    """Compare the top customers with equally sized random lists."""
    test_outcomes = evaluation_data["test_outcomes"]
    if not 1 <= capacity <= len(test_outcomes):
        raise ValueError("Capacity must be between 1 and the portfolio size.")
    model_defaults = int(evaluation_data["ranked_outcomes"][:capacity].sum())
    random_generator = np.random.default_rng(42)
    random_counts = []
    for trial in range(1000):
        positions = random_generator.choice(len(test_outcomes), size=capacity, replace=False)
        random_counts.append(int(test_outcomes[positions].sum()))
    random_mean = float(np.mean(random_counts))
    random_low, random_high = np.percentile(random_counts, [2.5, 97.5])
    evaluation = {
        "capacity": capacity,
        "model_defaults": model_defaults,
        "random_mean": random_mean,
        "random_low": float(random_low),
        "random_high": float(random_high),
        "total_defaults": evaluation_data["total_defaults"],
        "test_customers": len(test_outcomes),
    }
    return evaluation


def customer_history(portfolio: pd.DataFrame, customer_id: int):
    """Build a chronological table for the selected customer."""
    customer = portfolio.loc[portfolio["customer_id"] == customer_id].iloc[0]
    rows = []
    for month in MONTHS:
        code = int(customer[f"repayment_status_{month}"])
        if code == -1:
            status = "Paid duly (source label)"
        elif code > 0:
            status = f"{code} month(s) of delay"
        else:
            status = f"Undocumented code {code}"
        rows.append({
            "Month": month.capitalize(),
            "Bill amount (NT$)": customer[f"bill_amount_{month}"],
            "Payment amount (NT$)": customer[f"payment_amount_{month}"],
            "Repayment code": code,
            "Recorded repayment status": status,
        })
    return customer, pd.DataFrame(rows).set_index("Month")

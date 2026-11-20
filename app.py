"""Run with: python -m streamlit run app.py"""

from pathlib import Path
from urllib.error import URLError

import pandas as pd
import streamlit as st

from src.demo import customer_history, evaluate_capacity, prepare_demo


st.set_page_config(page_title="Payment Support", page_icon="☎", layout="wide")
SOURCE_PATH = Path(__file__).parent / "data" / "raw" / "credit_card_clients.csv"


@st.cache_data(show_spinner="Preparing the historical customer portfolio…")
def load_demo(source_version):
    """Cache review tables and outcomes used for capacity-based evaluation."""
    # Cache the resulting tables so changing controls does not retrain the model.
    return prepare_demo(SOURCE_PATH)


@st.cache_data(show_spinner=False)
def load_evaluation(evaluation_data, capacity):
    return evaluate_capacity(evaluation_data, capacity)


def support_review(portfolio, ranking, capacity):
    st.title("Who should we contact first?")
    st.write("Set your team's capacity, then review customers in order of estimated default risk.")
    priority_list = ranking.head(capacity).copy()
    first, second, third = st.columns(3)
    first.metric("Customers available", f"{len(ranking):,}")
    second.metric("Selected for review", f"{capacity:,}")
    third.metric("Portfolio selected", f"{capacity / len(ranking):.1%}")

    st.subheader("Priority list")
    st.caption("Select a row to open its payment history. Higher scores appear first.")
    selection = st.dataframe(
        priority_list,
        hide_index=True,
        on_select="rerun",
        selection_mode="single-row",
        key=f"priority_table_{capacity}",
        width="stretch",
        height=320,
        column_config={
            "priority": st.column_config.NumberColumn("Priority", format="%d"),
            "customer_id": st.column_config.NumberColumn("Customer ID", format="%d"),
            "risk_score": st.column_config.NumberColumn("Risk score", format="%.3f"),
        },
    )
    selected_rows = selection.selection.rows
    selected_position = selected_rows[0] if selected_rows else 0
    selected_customer = priority_list.iloc[selected_position]
    customer_id = int(selected_customer["customer_id"])
    customer, history = customer_history(portfolio, customer_id)

    st.divider()
    st.subheader(f"Customer {customer_id:,}")
    first, second, third = st.columns(3)
    first.metric("Priority", f"{int(selected_customer['priority']):,}")
    second.metric("Risk score", f"{selected_customer['risk_score']:.3f}")
    third.metric("Credit limit", f"NT${customer['credit_limit']:,.0f}")
    st.caption("Review the recorded history when preparing a supportive conversation.")
    st.line_chart(history[["Bill amount (NT$)", "Payment amount (NT$)"]], y_label="Amount (NT$)")
    st.dataframe(history, width="stretch")
    st.caption(
        "A bill amount is a statement balance. A payment amount is money paid toward debt. "
        "Code −1 is labelled 'paid duly' by the source. Codes −2 and 0 have undocumented meanings."
    )
    with st.expander("How to read the risk score"):
        st.write(
            "The score estimates next-month default risk using financial and payment history. "
            "It orders customers for review. A score of 0.70 expresses an estimate, "
            "and an individual customer's outcome remains uncertain."
        )
        st.write("The payment history provides observed context. It is not an individual explanation of the score.")


def final_evaluation(evaluation):
    st.title("Final historical evaluation")
    capacity = evaluation["capacity"]
    st.write(
        f"Select the highest-scoring {capacity:,} of the {evaluation['test_customers']:,} reserved customers. "
        f"Compare them with 1,000 random lists containing {capacity:,} customers each."
    )
    count = evaluation["model_defaults"]
    first, second, third = st.columns(3)
    first.metric("Recorded defaults identified", f"{count:,} / {capacity:,}")
    second.metric(f"Precision at {capacity:,}", f"{count / capacity:.1%}")
    third.metric(f"Recall at {capacity:,}", f"{count / evaluation['total_defaults']:.1%}")

    comparison = pd.DataFrame([
        {
            "Selection policy": "Random Forest",
            "Customers reviewed": capacity,
            "Defaults identified": count,
            f"Precision at {capacity:,} (%)": 100 * count / capacity,
            f"Recall at {capacity:,} (%)": 100 * count / evaluation["total_defaults"],
        },
        {
            "Selection policy": "Random selection, average",
            "Customers reviewed": capacity,
            "Defaults identified": evaluation["random_mean"],
            f"Precision at {capacity:,} (%)": 100 * evaluation["random_mean"] / capacity,
            f"Recall at {capacity:,} (%)": 100 * evaluation["random_mean"] / evaluation["total_defaults"],
        },
    ])
    st.dataframe(comparison.round(2), hide_index=True, width="stretch")
    chart_data = comparison.set_index("Selection policy")[["Defaults identified"]]
    st.bar_chart(chart_data, y_label=f"Recorded defaults in {capacity:,} reviews")
    st.write(
        f"The model identifies {count - evaluation['random_mean']:.1f} more recorded defaults "
        f"than the random-list average at the same workload. "
        f"The middle 95% of simulated random lists identify "
        f"{evaluation['random_low']:.0f}–{evaluation['random_high']:.0f} defaults."
    )
    with st.expander("What these results mean", expanded=True):
        st.write(
            f"There are {evaluation['total_defaults']:,} recorded defaults in this test set. "
            "Precision describes the concentration of defaults among the selected customers. "
            "Recall describes how many of all recorded defaults the list captures."
        )
        st.write(
            "These results assess historical targeting. A study of customer support would be "
            "needed to measure whether contacting customers prevents defaults."
        )
        st.write(
            f"{capacity:,} reviews cover {capacity / evaluation['test_customers']:.1%} of the test portfolio. "
            "Both policies review the same number of customers."
        )
    st.caption(
        "The sidebar capacity applies to both views. The notebook preserves the original 500-customer result. "
        "Other capacities are exploratory comparisons on this same test set; they are not new independent evaluations."
    )


st.sidebar.title("Payment Support")
page = st.sidebar.radio("View", ["Support review", "Final evaluation"])
st.sidebar.caption("Historical demo · Taiwan · 2005")
st.sidebar.write("A support team has limited time. Use the priority list to decide whose history to review first.")

try:
    # A changed local source invalidates the cached demo tables.
    source_version = SOURCE_PATH.stat().st_mtime_ns if SOURCE_PATH.is_file() else "official-uci"
    portfolio, ranking, evaluation_data = load_demo(source_version)
except (OSError, URLError, ValueError) as error:
    st.error(f"The demo could not load its source data. {error}")
    st.info("Check the UCI CSV in data/raw/credit_card_clients.csv or the internet connection. See README.md for setup.")
    st.stop()

capacity = st.sidebar.number_input(
    "Customers your team can contact", min_value=1,
    max_value=len(ranking), value=500, step=1, key="contact_capacity",
)

if page == "Support review":
    support_review(portfolio, ranking, capacity)
else:
    final_evaluation(load_evaluation(evaluation_data, capacity))

st.sidebar.divider()
st.sidebar.caption("The model uses financial/payment history and was fitted on 24,000 development customers.")
st.sidebar.markdown("[Data source and documentation](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients)")

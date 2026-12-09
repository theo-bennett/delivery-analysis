"""Delivery Analysis App, web page version. Run with: streamlit run app.py

It reuses the same functions as the terminal menu, so the logic is not repeated.
"""

# pandas is only used here to shape data for Streamlit's charts;
# all the calculations use our own functions.
import pandas as pd
import streamlit as st

from main import DATA_FILE, load_deliveries, count_records
from algorithms import get_values, find_min, find_max, calculate_mean
from analysis import NUMERIC_FIELDS, count_by, count_unique, values_for_stats

# Streamlit re-runs this whole script from top to bottom on every click.

st.set_page_config(page_title="Delivery Data Analysis", layout="wide")
st.title("Delivery Data Analysis")
st.write("Explore 1,000 parcel deliveries: costs, times, depots and drivers.")


# cache_data loads the CSV once and reuses it on every re-run.
@st.cache_data
def get_records():
    """Load the deliveries (cached) and return the list of dictionaries."""
    return load_deliveries(DATA_FILE)


# If the file is missing, show an error box and stop drawing the page.
try:
    records = get_records()
except FileNotFoundError:
    st.error("Could not find the data file: " + DATA_FILE)
    st.stop()

# Sidebar navigation: "page" holds the option the user clicked.
page = st.sidebar.radio("Choose a page", ["Dataset summary", "Statistics"])


if page == "Dataset summary":
    st.header("Dataset summary")

    # Dates are YYYY-MM-DD text, which sorts in date order.
    dates = get_values(records, "date")

    # st.columns makes side-by-side boxes; st.metric shows a big number.
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Records loaded", count_records(records))
    col2.metric("Date range", find_min(dates) + " to " + find_max(dates))
    col3.metric("Depots", count_unique(records, "depot_id"))
    col4.metric("Drivers", count_unique(records, "driver_id"))

    st.subheader("Deliveries by status")
    status_counts = count_by(records, "status")
    # Turn the counts dictionary into table rows (one dictionary per status).
    rows = []
    for status in status_counts:
        rows.append({"Status": status, "Deliveries": status_counts[status]})

    left, right = st.columns(2)
    left.table(rows)
    right.bar_chart(pd.DataFrame(rows).set_index("Status"))


elif page == "Statistics":
    st.header("Statistics for a numeric field")

    # A widget returns the user's choice, so it can be used like a variable.
    field = st.selectbox("Choose a field", NUMERIC_FIELDS)
    values = values_for_stats(records, field)

    if field == "actual_minutes":
        st.info("Cancelled deliveries are left out: their actual time is 0, "
                "which would wrongly pull the average down.")

    col1, col2, col3 = st.columns(3)
    col1.metric("Minimum", round(find_min(values), 2))
    col2.metric("Maximum", round(find_max(values), 2))
    col3.metric("Mean", round(calculate_mean(values), 2))

    # Histogram: group the values into 20 ranges and count each one.
    st.subheader("How the values are spread")
    spread = pd.cut(pd.Series(values), bins=20).value_counts(sort=False)
    spread.index = [round(b.mid, 1) for b in spread.index]
    st.bar_chart(spread)

"""
Delivery Analysis App - web page version (Streamlit).

Run it with:   streamlit run app.py

How Streamlit works, in short:
  - This whole script runs from top to bottom every time the user
    clicks or changes something on the page.
  - Each st.something(...) line draws something on the page.
  - Widgets such as st.selectbox return what the user picked, so we
    can use the answer like a normal variable.

The data loading and calculations are NOT written again here. We reuse
the same functions as the terminal menu (main.py), so both versions
always give the same answers.
"""

import pandas as pd
import streamlit as st

from main import DATA_FILE, load_deliveries, count_records
from algorithms import get_values, find_min, find_max, calculate_mean
from analysis import NUMERIC_FIELDS, count_by, count_unique, values_for_stats


# Page settings: the browser tab title, and use the full screen width.
st.set_page_config(page_title="Delivery Data Analysis", layout="wide")
st.title("Delivery Data Analysis")
st.write("Explore 1,000 parcel deliveries: costs, times, depots and drivers.")


# Because the script re-runs on every click, reading the CSV each time
# would be slow. @st.cache_data remembers the result the first time,
# then hands back the saved copy on every re-run.
@st.cache_data
def get_records():
    return load_deliveries(DATA_FILE)


# If the file is missing, show a red error box and stop drawing the page.
try:
    records = get_records()
except FileNotFoundError:
    st.error("Could not find the data file: " + DATA_FILE)
    st.stop()


# Navigation: a list of pages in the left sidebar. "page" holds the one
# the user clicked. Later pieces (filter, search, sort, reports,
# verification, comparison) will be added to this list.
page = st.sidebar.radio("Choose a page", ["Dataset summary", "Statistics"])


if page == "Dataset summary":
    st.header("Dataset summary")

    # Dates are "YYYY-MM-DD" text, which sorts in date order,
    # so our own find_min/find_max give the first and last dates.
    dates = get_values(records, "date")

    # st.columns splits the row into 4 side-by-side boxes;
    # st.metric shows a big number with a label.
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Records loaded", count_records(records))
    col2.metric("Date range", find_min(dates) + " to " + find_max(dates))
    col3.metric("Depots", count_unique(records, "depot_id"))
    col4.metric("Drivers", count_unique(records, "driver_id"))

    st.subheader("Deliveries by status")
    status_counts = count_by(records, "status")

    # Build a list of rows (one dictionary per status) for the table.
    rows = []
    for status in status_counts:
        rows.append({"Status": status, "Deliveries": status_counts[status]})

    # Table on the left, bar chart on the right.
    left, right = st.columns(2)
    left.table(rows)
    # st.bar_chart needs a pandas DataFrame, using Status as the labels.
    right.bar_chart(pd.DataFrame(rows).set_index("Status"))


elif page == "Statistics":
    st.header("Statistics for a numeric field")

    # A dropdown list. Whatever the user picks is stored in "field".
    field = st.selectbox("Choose a field", NUMERIC_FIELDS)
    values = values_for_stats(records, field)

    if field == "actual_minutes":
        st.info("Cancelled deliveries are left out: their actual time is 0, "
                "which would wrongly pull the average down.")

    # Our own algorithms from algorithms.py, rounded to 2 decimal places.
    col1, col2, col3 = st.columns(3)
    col1.metric("Minimum", round(find_min(values), 2))
    col2.metric("Maximum", round(find_max(values), 2))
    col3.metric("Mean", round(calculate_mean(values), 2))

    # A histogram: split the values into 20 ranges ("bins") and count
    # how many deliveries fall into each, to show how values are spread.
    st.subheader("How the values are spread")
    bins = pd.cut(pd.Series(values), bins=20)
    spread = bins.value_counts(sort=False)
    # Label each bar with the middle value of its range.
    spread.index = [round(b.mid, 1) for b in spread.index]
    st.bar_chart(spread)

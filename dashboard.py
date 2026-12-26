import streamlit as st
import pandas as pd
import plotly.express as px

from SQL_Analysis.sql_queries import queries, run_query

st.set_page_config(
    page_title="Loan Risk Management",
    page_icon="📊",
    layout="wide"
)

st.title("Loan Risk Management Dashboard")

# Sidebar
st.sidebar.title("Navigation")

page = st.sidebar.selectbox(
    "Select Page",
    [
        "Dashboard Overview",
        "Financial Analysis",
        "SQL Query Execution"
    ]
)

# --------------------------------
# PAGE 1: DASHBOARD OVERVIEW
# --------------------------------

if page == "Dashboard Overview":

    st.header("Loan Application Overview")

    df = run_query(queries["02 — All loan data"])

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Applications",
        f"{len(df):,}"
    )

    approved = (
        df["NAME_CONTRACT_STATUS"] == "Approved"
    ).sum()

    refused = (
        df["NAME_CONTRACT_STATUS"] == "Refused"
    ).sum()

    col2.metric("Approved Applications", f"{approved:,}")
    col3.metric("Refused Applications", f"{refused:,}")

    # Loan status chart
    status_df = run_query(
        queries["09 — Applications by status"]
    )

    fig = px.bar(
        status_df,
        x="NAME_CONTRACT_STATUS",
        y="total_applications",
        title="Applications by Contract Status"
    )

    st.plotly_chart(fig, width="stretch")


# --------------------------------
# PAGE 2: FINANCIAL ANALYSIS
# --------------------------------

elif page == "Financial Analysis":

    st.header("Financial Analysis")

    col1, col2 = st.columns(2)

    with col1:

        credit_df = run_query(
            queries["07 — Total credit amount"]
        )

        st.metric(
            "Total Credit Amount",
            f"{credit_df.iloc[0, 0]:,.2f}"
        )

    with col2:

        application_df = run_query(
            queries["08 — Average application amount"]
        )

        st.metric(
            "Average Application Amount",
            f"{application_df.iloc[0, 0]:,.2f}"
        )

    # Average credit by status
    avg_df = run_query(
        queries["14 — Average credit by status"]
    )

    fig = px.bar(
        avg_df,
        x="NAME_CONTRACT_STATUS",
        y="average_credit",
        title="Average Credit by Contract Status"
    )

    st.plotly_chart(fig, width="stretch")


# --------------------------------
# PAGE 3: SQL QUERY EXECUTION
# --------------------------------

elif page == "SQL Query Execution":

    st.header("Execute Your 20 SQL Queries")

    selected_query = st.selectbox(
        "Select SQL Query",
        list(queries.keys())
    )

    if st.button("Run SQL Query"):

        try:

            result = run_query(queries[selected_query])

            st.success("Query executed successfully!")

            st.subheader(selected_query)

            st.dataframe(
                result,
                width="stretch"
            )

            st.download_button(
                label="Download CSV",
                data=result.to_csv(index=False),
                file_name="sql_query_result.csv",
                mime="text/csv"
            )

        except Exception as e:

            st.error(f"Query execution failed: {e}")
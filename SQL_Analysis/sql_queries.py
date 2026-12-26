from SQL_Analysis.database import get_connection
import pandas as pd
import streamlit as st

queries = {
    "01 — Show databases": "SHOW DATABASES",
    "02 — All loan data": "SELECT * FROM loan_data",
    "03 — Contract type and status": """
        SELECT NAME_CONTRACT_TYPE, NAME_CONTRACT_STATUS
        FROM loan_data
    """,
    "04 — Refused applications": """
        SELECT * FROM loan_data
        WHERE NAME_CONTRACT_STATUS = 'Refused'
    """,
    "05 — Repeater clients": """
        SELECT * FROM loan_data
        WHERE NAME_CLIENT_TYPE = 'Repeater'
    """,
    "06 — Total applications": """
        SELECT COUNT(*) AS total_applications
        FROM loan_data
    """,
    "07 — Total credit amount": """
        SELECT SUM(AMT_CREDIT) AS total_credit_amount
        FROM loan_data
    """,
    "08 — Average application amount": """
        SELECT AVG(AMT_APPLICATION) AS average_application_amount
        FROM loan_data
    """,
    "09 — Applications by status": """
        SELECT NAME_CONTRACT_STATUS, COUNT(*) AS total_applications
        FROM loan_data
        GROUP BY NAME_CONTRACT_STATUS
        ORDER BY total_applications DESC
    """,
    "10 — Average annuity by contract type": """
        SELECT NAME_CONTRACT_TYPE, AVG(AMT_ANNUITY) AS average_annuity
        FROM loan_data
        GROUP BY NAME_CONTRACT_TYPE
    """,
    "11 — Credit over 500,000": """
        SELECT * FROM loan_data
        WHERE AMT_CREDIT > 500000
    """,
    "12 — Down payment over 50,000": """
        SELECT * FROM loan_data
        WHERE AMT_DOWN_PAYMENT > 50000
    """,
    "13 — Applications by client type": """
        SELECT NAME_CLIENT_TYPE, COUNT(*) AS total_applications
        FROM loan_data
        GROUP BY NAME_CLIENT_TYPE
        ORDER BY total_applications DESC
    """,
    "14 — Average credit by status": """
        SELECT NAME_CONTRACT_STATUS, AVG(AMT_CREDIT) AS average_credit
        FROM loan_data
        GROUP BY NAME_CONTRACT_STATUS
    """,
    "15 — Top 5 product combinations": """
        SELECT PRODUCT_COMBINATION, COUNT(*) AS total_applications
        FROM loan_data
        GROUP BY PRODUCT_COMBINATION
        ORDER BY total_applications DESC
        LIMIT 5
    """,
    "16 — Total credit for approved and refused applications": """
        SELECT NAME_CONTRACT_STATUS, SUM(AMT_CREDIT) AS total_credit
        FROM loan_data
        WHERE NAME_CONTRACT_STATUS IN ('Approved', 'Refused')
        GROUP BY NAME_CONTRACT_STATUS
    """,
    "17 — Top 3 contract types by average credit": """
        SELECT NAME_CONTRACT_TYPE, AVG(AMT_CREDIT) AS average_credit
        FROM loan_data
        GROUP BY NAME_CONTRACT_TYPE
        ORDER BY average_credit DESC
        LIMIT 3
    """,
    "18 — Application amount by payment type": """
        SELECT NAME_PAYMENT_TYPE,
               SUM(AMT_APPLICATION) AS total_application_amount
        FROM loan_data
        GROUP BY NAME_PAYMENT_TYPE
        ORDER BY total_application_amount DESC
    """,
    "19 — Top 5 seller industries by credit": """
        SELECT NAME_SELLER_INDUSTRY, SUM(AMT_CREDIT) AS total_credit
        FROM loan_data
        GROUP BY NAME_SELLER_INDUSTRY
        ORDER BY total_credit DESC
        LIMIT 5
    """,
    "20 — Approval percentage by contract type": """
        SELECT
            NAME_CONTRACT_TYPE,
            COUNT(*) AS total_applications,
            SUM(CASE WHEN NAME_CONTRACT_STATUS = 'Approved' THEN 1 ELSE 0 END)
                AS approved_applications,
            ROUND(
                100.0 * SUM(
                    CASE WHEN NAME_CONTRACT_STATUS = 'Approved' THEN 1 ELSE 0 END
                ) / COUNT(*),
                2
            ) AS approval_percentage
        FROM loan_data
        GROUP BY NAME_CONTRACT_TYPE
    """,
}



@st.cache_data(ttl=3600)
def run_query(query):

    conn = get_connection()

    try:
        df = pd.read_sql_query(query, conn)
        return df

    finally:
        conn.close()


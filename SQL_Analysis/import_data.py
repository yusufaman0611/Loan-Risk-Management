import tomllib
from pathlib import Path

import certifi
import mysql.connector
import pandas as pd
from sqlalchemy import create_engine, URL

# Project main folder
ROOT = Path(__file__).resolve().parent.parent

# Step 1: Read cleaned dataset
df = pd.read_csv(ROOT / "Dataset" / "Cleaned_data" / "loan_data_cleaned.csv")

print("Dataset loaded successfully")
print(df.shape)

# Step 2: Read database details from .streamlit/secrets.toml
with open(ROOT / ".streamlit" / "secrets.toml", "rb") as f:
    config = tomllib.load(f)["mysql"]

# TiDB Cloud needs a secure (SSL) connection
ssl_args = {
    "ssl_ca": certifi.where(),
    "ssl_verify_cert": True,
    "ssl_verify_identity": True,
}

# Step 3: Create the database if it does not exist
conn = mysql.connector.connect(
    host=config["host"],
    port=config["port"],
    user=config["user"],
    password=config["password"],
    **ssl_args,
)
conn.cursor().execute(f"CREATE DATABASE IF NOT EXISTS `{config['database']}`")
conn.close()

# Step 4: Import data into MySQL
engine = create_engine(
    URL.create(
        "mysql+mysqlconnector",
        username=config["user"],
        password=config["password"],
        host=config["host"],
        port=config["port"],
        database=config["database"],
    ),
    connect_args=ssl_args,
)

df.to_sql(
    name="loan_data",
    con=engine,
    if_exists="replace",
    index=False,
    chunksize=1000
)

print("Data imported successfully!")

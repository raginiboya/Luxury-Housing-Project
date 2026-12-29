import os

import pandas as pd
from sqlalchemy import create_engine

# read cleaned csv
df = pd.read_csv("cleaned_luxury_housing.csv")

# MySQL connection (password comes from an environment variable, never hardcode it)
username = os.environ.get("MYSQL_USER", "root")
password = os.environ.get("MYSQL_PASSWORD")
host = os.environ.get("MYSQL_HOST", "localhost")
database = os.environ.get("MYSQL_DATABASE", "luxury_housing_db")

if not password:
    raise SystemExit(
        "Set the MYSQL_PASSWORD environment variable before running this script."
    )

engine = create_engine(f"mysql+pymysql://{username}:{password}@{host}/{database}")

# import into MySQL
df.to_sql(
    "luxury_housing_data",
    con=engine,
    if_exists="replace",
    index=False
)
print("Data imported successfully into MySQL!")

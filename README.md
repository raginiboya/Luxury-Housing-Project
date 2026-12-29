# 🏡 Luxury Housing Market Analysis Project

![Luxury Housing Market Dashboard](Luxuryhousing_dashboard.png)

## 📌 Project Overview

This is an end-to-end Data Analytics project that analyzes luxury housing market data in Bangalore. The project demonstrates the complete data pipeline including data cleaning, SQL database operations, and interactive dashboard development using Power BI.

---

## 🎯 Objectives

- Clean and preprocess raw housing dataset using Python  
- Store structured data into SQL database  
- Perform SQL validation and analysis queries  
- Build an interactive Power BI dashboard  
- Generate business insights for decision-making  

---

## 🛠 Tools & Technologies Used

- Python (Pandas, NumPy)
- SQL (MySQL)
- Power BI
- GitHub
- Data Visualization
- Data Cleaning & Feature Engineering

---

## 📂 Project Files

### 🐍 Python Scripts

- `data_cleaning.py` — Cleans raw dataset
- `mysql_import.py` — Loads cleaned data into SQL database

---

### 🗄 SQL Scripts

- `table_schema.sql` — Table creation
- `insert_queries.sql` — Data insertion
- `analysis_queries.sql` — Business queries

---

### 📊 Power BI Dashboard

File:
LUXURY HOUSING.pbix

Dashboard Includes:

- Total Revenue KPI
- Total Bookings KPI
- Top Builder Performance
- Booking Status Analysis
- Geographical Insights

---

### 📁 Dataset

- `Luxury_Housing_Bangalore.csv`
- `cleaned_luxury_housing.csv`

---

### 📑 Documentation

- `Project_Documentation.pdf`

Includes:

- Pipeline Steps
- Business Insights
- SQL Query Results
- Dashboard Explanation

---

## 📈 Key Business Insights

- Prestige and L&T Realty generate the highest revenue among builders.
- Majority of bookings fall under completed status.
- Certain Bangalore areas show higher luxury housing demand.
- Average ticket price varies significantly across developers.
- Builders with strong connectivity and amenities attract higher bookings.

---

## 🚀 Project Workflow

1. Data Collection  
2. Data Cleaning using Python  
3. Feature Engineering  
4. Load Data into SQL  
5. Run SQL Validation Queries  
6. Create Power BI Dashboard  
7. Generate Business Insights  

---

---

## ▶️ How to Run

1. Clone the repository and install the Python dependencies:

   ```bash
   git clone https://github.com/raginiboya/Luxury-Housing-Project.git
   cd Luxury-Housing-Project
   pip install -r requirements.txt
   ```

2. Clean the raw dataset (reads `Luxury_Housing_Bangalore.csv`, writes `cleaned_luxury_housing.csv`):

   ```bash
   python data_cleaning.py
   ```

3. Create a MySQL database named `luxury_housing_db`, then set your MySQL password as an environment variable (never hardcode it in code):

   ```bash
   # macOS/Linux
   export MYSQL_PASSWORD="your-mysql-password"
   # Windows PowerShell
   $env:MYSQL_PASSWORD="your-mysql-password"
   ```

   Optional overrides: `MYSQL_USER` (default `root`), `MYSQL_HOST` (default `localhost`), `MYSQL_DATABASE` (default `luxury_housing_db`).

4. Load the cleaned data into MySQL:

   ```bash
   python mysql_import.py
   ```

5. Run the SQL scripts (`table_schema.sql`, `insert_queries.sql`, `analysis_queries.sql`) in MySQL, and open `LUXURY HOUSING.pbix` in Power BI Desktop to view the dashboard.

---

## 👩‍💻 Author

**Name:** Ragini Boya  
**Course:** Data Science — GUVI  
**Project Type:** End-to-End Data Analytics Project
> **Note:** The dataset does not contain a `Booking_Status` column, so booking behaviour is analysed using `Transaction_Type` (Primary/Secondary) and property counts by micro-market, sales channel, and possession status.

# 📊 Amazon Sales Analytics & Sales Prediction

An end-to-end Sales Analytics and Forecasting project built using **Snowflake, Databricks, Power BI, Python, XGBoost, and Streamlit** to analyze Amazon sales performance, identify key business drivers, and predict future sales revenue.

This project combines **Data Warehousing, Business Intelligence, Machine Learning, and Application Deployment** to support data-driven business decision-making.

---

# 📌 Project Overview

Amazon generates thousands of transactions across multiple products, categories, states, and fulfilment channels.

The objective of this project was to:

- Analyze sales performance
- Identify revenue drivers
- Monitor inventory utilization
- Understand customer demand patterns
- Forecast future sales revenue
- Support business decision-making through dashboards and predictive analytics

---

# 🎯 Business Problem

Businesses often face challenges such as:

- Identifying top-performing products
- Understanding regional sales trends
- Managing inventory efficiently
- Forecasting future sales demand
- Optimizing fulfilment operations

Without proper analytics, organizations risk:

- Inventory shortages
- Excess stock
- Revenue loss
- Poor demand planning

This project aims to solve these challenges through data analytics and machine learning.

---

# 🏗️ Solution Architecture

```text
Raw Datasets
     ↓
Snowflake Data Warehouse
     ↓
Star Schema Data Model
     ↓
Databricks Data Processing
     ↓
Feature Engineering
     ↓
Machine Learning Models
     ↓
Power BI Dashboards
     ↓
Streamlit Prediction Application
```

---

# ⚙️ Technology Stack

| Technology | Purpose |
|------------|----------|
| Snowflake | Cloud Data Warehouse |
| Databricks | Data Processing & Analytics |
| Python | Data Cleaning & Machine Learning |
| Power BI | Dashboard Development |
| Streamlit | Model Deployment |
| Scikit-Learn | Machine Learning |
| XGBoost | Sales Forecasting |
| SQL | Data Querying & Transformation |

---

# 📂 Datasets Used

## 1. Sales Dataset

Contains:

- Order ID
- SKU
- Quantity
- Sales Amount
- Order Status
- Fulfilment Details
- Customer Location

### Records

```text
128,975+
```

---

## 2. Product Dataset

Contains:

- Product Category
- Product Style
- SKU Information

---

## 3. Inventory Dataset

Contains:

- Stock Levels
- Product Size
- Product Color

---

## 4. Revenue Dataset

Contains:

- Monthly Revenue Information
- Sales Trends

---

# 🗄️ Data Warehouse Design

A Star Schema was designed in Snowflake.

## Fact Table

### FACT_SALES

Contains:

- Order Details
- Sales Amount
- Quantity
- Revenue Metrics

---

## Dimension Tables

### DIM_PRODUCT

Contains:

- Product Category
- Product Attributes

### DIM_INVENTORY

Contains:

- Inventory Information
- Product Availability

---

## Schema Design

```text
              DIM_PRODUCT
                    |
                    |
FACT_SALES ---------|
                    |
                    |
              DIM_INVENTORY
```

This structure improves query performance and reporting efficiency.

---

# 🧹 Data Cleaning & Preparation

Performed using Databricks and Python.

### Data Quality Checks

- Missing Value Analysis
- Duplicate Detection
- Data Type Validation
- SKU Matching Validation
- Revenue Validation

### Missing Value Treatment

Examples:

- Ship City → Unknown
- Ship State → Unknown
- Sales Amount → 0
- Order Status → Unknown

---

# 📈 Exploratory Data Analysis

The data was analyzed to identify:

- Sales Trends
- Category Performance
- Revenue Drivers
- Inventory Utilization
- Regional Performance

---

# 📊 Key Business Metrics

| Metric | Value |
|----------|----------|
| Total Revenue | ₹71.67 Million |
| Total Orders | 103K+ |
| Units Sold | 110.82K |
| Average Order Value | ₹695.36 |

---

# 🏆 Category Analysis

Top Revenue Generating Categories:

| Category | Revenue |
|-----------|-----------|
| Set | ₹39.20M |
| Kurta | ₹21.30M |
| Western Dress | ₹11.22M |

### Key Finding

The "Set" category contributed the highest revenue and emerged as the strongest product segment.

---

# 🌎 Regional Analysis

Top Revenue Generating States:

| State | Revenue |
|----------|----------|
| Maharashtra | ₹13.34M |
| Karnataka | ₹10.48M |
| Telangana | ₹6.92M |

### Key Finding

Maharashtra generated the highest sales revenue and represented the strongest market.

---

# 📦 Inventory Analysis

Most Popular Product Sizes:

- M
- L
- XL

### Recommendation

Maintain higher inventory levels for these sizes to reduce stockouts.

---

# 📊 Power BI Dashboard

Developed interactive dashboards to monitor:

### Executive Dashboard

- Total Revenue
- Orders
- Units Sold
- Average Order Value

### Sales Performance Dashboard

- Revenue by Category
- Revenue by State
- Top Products

### Operational Dashboard

- Inventory Analysis
- Fulfilment Analysis
- Order Status Tracking

---

# 🤖 Machine Learning

## Business Objective

Predict future sales revenue using historical sales data.

Target Variable:

```text
Sales Amount
```

---

## Feature Engineering

Created:

- Month
- Quarter
- Day
- Category Encoding
- State Encoding
- Fulfilment Encoding

---

## Models Developed

### Random Forest Regressor

Results:

```text
R² = 0.350
```

---

### XGBoost Regressor

Results:

```text
R² = 0.414
MAE = 152.03
RMSE = 216.40
```

---

## Model Comparison

| Model | R² Score |
|----------|----------|
| Random Forest | 0.350 |
| XGBoost | 0.414 |

### Selected Model

✅ XGBoost Regressor

Reason:

- Higher R² Score
- Lower Prediction Error
- Better Forecasting Performance

---

# 🔍 Feature Importance

Top Contributors:

1. Product Category
2. Quantity Ordered
3. Fulfilment Type
4. State
5. Seasonal Trends

### Key Finding

Product Category contributed approximately:

```text
85.44%
```

of predictive importance.

---

# 🚀 Streamlit Deployment

A Streamlit application was developed for real-time sales prediction.

### User Inputs

- Product Category
- Quantity
- State
- Fulfilment Type

### Output

- Predicted Sales Revenue

This allows business users to forecast expected sales without requiring technical knowledge.

---

# 📊 Business Recommendations

### Recommendation 1

Focus marketing efforts on:

- Set
- Kurta
- Western Dress

categories.

---

### Recommendation 2

Increase inventory allocation for:

- M
- L
- XL

sizes.

---

### Recommendation 3

Expand business operations in:

- Maharashtra
- Karnataka
- Telangana

---

### Recommendation 4

Use XGBoost-based forecasting to improve demand planning and inventory management.

---

# 📈 Results Achieved

✅ Analyzed 128,975+ sales transactions

✅ Built Snowflake Data Warehouse using Star Schema

✅ Developed Power BI dashboards for business monitoring

✅ Identified top-performing categories and regions

✅ Built Random Forest and XGBoost forecasting models

✅ Achieved R² Score of 0.414 using XGBoost

✅ Created a Streamlit-based Sales Prediction Application

✅ Generated actionable business recommendations

---

# 🧠 Skills Demonstrated

- SQL
- Snowflake
- Databricks
- Python
- Power BI
- Data Warehousing
- Data Modeling
- Data Cleaning
- Exploratory Data Analysis (EDA)
- Machine Learning
- Random Forest
- XGBoost
- Sales Forecasting
- Streamlit
- Business Intelligence

---

# 📷 Demo Screenshots

## Power BI Dashboard

Add Dashboard Screenshots Here

```text
screenshots/dashboard1.png
screenshots/dashboard2.png
screenshots/dashboard3.png
```

---

## Streamlit Application

Add Streamlit Screenshots Here

```text
screenshots/streamlit-app.png
```

---

## Databricks Workflow

Add Databricks Notebook Screenshots Here

```text
screenshots/databricks-analysis.png
```

---

# 🔮 Future Enhancements

- Real-Time Data Pipeline
- Automated Inventory Alerts
- Demand Forecasting Dashboard
- Customer Segmentation
- Deep Learning Models
- Time Series Forecasting

---

# 👨‍💻 Author

**Shaswathe R**

- LinkedIn: https://linkedin.com/in/shaswathe
- GitHub: https://github.com/shaswathe

---

⭐ If you found this project useful, consider giving it a star on GitHub.

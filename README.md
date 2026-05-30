# 📊 Business Sales Performance Analytics Dashboard

🚀 **Future Interns – Data Science & Analytics Internship**  
**Task 1: Business Sales Performance Analytics**

---

## 📌 Project Overview

This project focuses on analyzing business sales data to uncover meaningful insights related to revenue performance, customer purchasing trends, top-selling products, and regional sales distribution.

Using **Python (Pandas, Matplotlib, & Seaborn)**, professional data visualizations and dashboards were developed to transform raw sales data into actionable business insights that support strategic decision-making.

The analysis is designed to simulate a real-world business analytics scenario where organizations monitor KPIs, identify growth opportunities, and optimize sales performance.

---

## 🎯 Business Objectives

The primary objectives of this analysis were:
* Analyze overall business revenue performance
* Identify top-performing products
* Evaluate regional and state-wise sales trends
* Track sales growth over time (monthly & quarterly)
* Discover high-value business opportunities
* Build client-ready static dashboard visualizations (saved as PNGs)
* Generate actionable business recommendations

---

## 🛠️ Tools & Technologies Used

* **Python** for core data analysis and dashboard script execution
* **Pandas & NumPy** for data cleaning, transformation, and feature engineering
* **Matplotlib & Seaborn** for dashboard development & visualizations
* **CSV Dataset** as the raw sales data source
* **GitHub** for project documentation & version control

---

## 📂 Dataset Information

The dataset contains transactional retail sales records including:
* **Order IDs** & **Dates** (Order Date, Ship Date)
* **Shipping Modes**
* **Customer Details** (Customer ID, Customer Name, Customer Segment)
* **Geographical Information** (City, State, Region)
* **Product Details** (Product ID, Category, Sub-Category, Product Name)
* **Transactional Metrics** (Sales Unit Price, Quantity Sold, Discount, Profit)

---

## 🧹 Data Cleaning & Preprocessing

Before visualization, the dataset was cleaned and transformed using Python (Pandas).

**Data Preparation Steps:**
1. **Validation:** Inspected the dataset for any missing or null values (confirmed zero null values).
2. **Feature Engineering:** 
   * Calculated **Revenue**: `Sales * Quantity`
   * Calculated **Net Revenue**: `Revenue * (1 - Discount)`
   * Calculated **Profit Margin (%)**: `(Profit / Net_Revenue) * 100`
   * Calculated **Shipping Days**: `Ship_Date - Order_Date`
3. **Time-Series Extraction:** Extracted Year, Month, Quarter, and Month Name to study temporal trends.
4. **Data Optimization:** Handled date formats and numeric columns seamlessly.

---

## 📊 Dashboard Visualizations

The script generates two professional dashboard images:

### 1. `dashboard_overview.png`
* **Revenue by Category** (Bar Chart)
* **Revenue by Region** (Horizontal Bar)
* **Monthly Revenue Trend** (Line Chart)
* **Profit Margin Share by Category** (Donut Chart)
* **Top 10 Products by Revenue** (Horizontal Bar)

### 2. `dashboard_deepdive.png`
* **Revenue by Sub-Category** (Bar Chart)
* **Revenue by Customer Segment** (Pie Chart)
* **Quarterly Revenue Breakdown** (Column Chart)
* **Profit vs Revenue Correlation** (Scatter Plot)
* **Top 10 States by Revenue** (Bar Chart)
* **Avg Profit Margin by Discount Band** (Bar Chart)

---

## 💡 Key Insights

* **Technology Category Dominates:** Accounts for 86% of total revenue (Rs 78.2L), driven heavily by the Apple iPhone 14.
* **Geographical Leaders:** The **South region** generates the highest revenue (Rs 31.4L), with **Uttar Pradesh** leading among all Indian states.
* **Discount Impact:** Applying discounts higher than 10% drops average profit margins significantly. Cap discounts at 5–10% to protect profitability.
* **Corporate Value:** The **Corporate segment** brings in the highest Average Order Value (AOV).
* **Peak Trends:** Sales peak during October, December, and January, representing highly seasonal demand.

### 🎯 KEY TAKEAWAYS
* ✔ **Focus marketing** on high-performing products (like Apple iPhone 14 and HP Pavilion 15).
* ✔ **Expand business** and replication strategies in low-performing regions (Central & East).
* ✔ **Improve inventory planning** during peak months (Oct, Dec, Jan) to meet high demand.
* ✔ **Optimize pricing strategy** by keeping discounts low (max 5-10%) for better profitability.
* ✔ **Increase B2B customer retention** through targeted corporate loyalty programs.

---

## 🚀 How to Run

1. **Install dependencies:**
   ```bash
   pip install pandas numpy matplotlib seaborn
   ```

2. **Run the analysis:**
   ```bash
   python analysis.py
   ```

*The terminal will display the full KPI report and print the 7 business insights, while the dashboard images (`dashboard_overview.png` & `dashboard_deepdive.png`) will be automatically saved and opened on your screen.*

---



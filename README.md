# 📊 Exploratory Data Analysis on Superstore Management System with Auto-Order

An end-to-end EDA project analyzing retail sales, customer behavior, and inventory data for a simulated superstore, with a data-driven automated reorder system to reduce stockouts and overstocking.

> Final-year MCA project | Khwaja Moinuddin Chishti Language University, Lucknow

---

## 🎯 Overview

This project analyzes 1,000 synthetic retail orders to uncover sales trends, profit drivers, and customer purchasing patterns, then uses those insights to power an automated inventory reordering system — predicting restock needs before a product runs out.

**Key questions explored:**
- Which product categories and regions drive the most sales and profit?
- How do sales and profit trend over time?
- Which customer segments are most valuable?
- Can stock levels be monitored automatically to trigger smart reorders?

---

## 🗂️ Dataset

- **Size:** 1,000 orders × 25 attributes
- **Generated using:** Python + [Faker](https://faker.readthedocs.io/) library, to simulate realistic order, customer, product, and inventory data
- **Fields include:** Order ID, Order/Ship Date, Customer details, Product Category, Region, Quantity, Unit Price, Discount, Sales Amount, Cost Price, Profit, Payment Mode, Delivery Status, Stock Left, Auto-Reorder flag

**Data quality:** Verified 0 missing values and 0 duplicate rows before analysis.

---

## 🛠️ Tools & Libraries

| Category | Tools |
|---|---|
| Language | Python |
| Data Handling | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Environment | Jupyter Notebook |
| Data Simulation | Faker |

---

## 🔍 Analysis Performed

1. **Data Quality Check** — missing values, duplicates
2. **Univariate Analysis** — distribution of categorical (Segment, Category, Region, Payment Mode) and numerical (Quantity, Price, Sales, Profit) variables
3. **Bivariate Analysis** — Sales & Profit by Category and Region
4. **Time-Series Analysis** — monthly sales, profit, and order trends
5. **Correlation Analysis** — relationship between price, quantity, cost, and profit
6. **Customer Segment Analysis** — Consumer vs Corporate vs Home Office performance

---

## 📈 Key Insights

- **Furniture** generated the highest total revenue (**₹36.4L**), while **Electronics** had the best profit margin (**25.7%**)
- **West region** led in both sales volume and profitability (**₹36.6L sales, 25.6% margin**)
- **Corporate customers** placed the highest-value orders on average (**₹14,145/order**)
- **Sales Amount and Cost Price** are strongly correlated (**0.98**), as expected in a cost-plus pricing model
- Only **19.3%** of orders triggered an auto-reorder alert, indicating healthy stock levels for most of the catalog
🔗 **[Live Interactive Dashboard](https://abulhasan442.github.io/superstore-eda-auto-order/superstore_dashboard.html)**
---

## 🤖 Auto-Order System

The project includes a rule-based automated reordering module:
- Continuously monitors `Stock Left` for every product
- Triggers a restock request automatically when stock falls below a defined threshold
- Designed to minimize both stockouts (lost sales) and overstocking (holding costs)

**System design included:**
- Level 0 & Level 1 Data Flow Diagrams (DFD)
- Entity Relationship Diagram (ER) covering Product, Order, Customer, Inventory, and Supplier entities

---

## 📁 Project Structure

```
├── data_generation.py        # Generates the synthetic superstore dataset using Faker
├── eda_analysis.ipynb        # Full exploratory data analysis notebook
├── Superstore_Management_System.csv   # Generated dataset
├── dissertation_report.pdf   # Full project report (system design, methodology, output)
└── README.md
```

---

## 🚀 How to Run

```bash
pip install pandas numpy matplotlib seaborn faker

# Step 1: Generate the dataset
python data_generation.py

# Step 2: Run the analysis notebook
jupyter notebook eda_analysis.ipynb
```

---

## 🔮 Future Enhancements

- Replace rule-based reordering with ML-based demand forecasting
- Real-time data pipeline for live inventory updates
- Interactive dashboard (Power BI / Streamlit) for management reporting
- Integration with external factors (seasonality, market trends) for smarter predictions

---

## 👤 Author

**Abul Hasan**
MCA, Khwaja Moinuddin Chishti Language University, Lucknow
📧 amanrizvi442@gmail.com | [LinkedIn](https://www.linkedin.com/in/abul-hasan-a249a4335)

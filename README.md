# 🇿🇦 South African E-Commerce Sales Analytics 🛒📊

A Python-based data analytics and business intelligence project analysing **600 simulated e-commerce sales transactions**. The project uses Pandas to prepare and analyse the dataset and Matplotlib to produce **12 visualisations** covering revenue, products, customers, payment methods, sales channels and estimated profitability.

> ⚠️ **Data Note:** The dataset is simulated for learning and portfolio demonstration. It does not represent actual transactions from South African e-commerce retailers.

## 📌 Project Overview

The project demonstrates an end-to-end Exploratory Data Analysis (EDA) workflow using a structured sales dataset. It calculates sales and profit measures, examines performance across different business dimensions and creates a multi-chart dashboard.

## 🛠️ Technologies Used

- 🐍 **Python** – Programming language used for data analytics.
- 🐼 **Pandas** – Data cleaning, manipulation and analysis.
- 📊 **Matplotlib** – Data visualisation and dashboard creation.
- 💻 **Visual Studio Code** – Development environment.

## 📂 Dataset Description

**File:** `south_african_ecommerce_analytics.csv`

The dataset contains **600 simulated sales records and 15 columns**:

| # | Column | Description |
|---|---|---|
| 1️⃣ | `Order_ID` | Unique order identifier |
| 2️⃣ | `Order_Date` | Date of the transaction |
| 3️⃣ | `Province` | South African province |
| 4️⃣ | `Category` | Product category |
| 5️⃣ | `Product` | Product name |
| 6️⃣ | `Quantity` | Number of units purchased |
| 7️⃣ | `Unit_Price_ZAR` | Unit price in ZAR |
| 8️⃣ | `Discount_Rate` | Discount applied |
| 9️⃣ | `Shipping_ZAR` | Shipping cost in ZAR |
| 🔟 | `Revenue_ZAR` | Transaction revenue in ZAR |
| 1️⃣1️⃣ | `Estimated_Cost_ZAR` | Estimated product cost |
| 1️⃣2️⃣ | `Estimated_Profit_ZAR` | Estimated transaction profit |
| 1️⃣3️⃣ | `Sales_Channel` | Sales channel |
| 1️⃣4️⃣ | `Payment_Method` | Payment method |
| 1️⃣5️⃣ | `Customer_Type` | Customer classification |

The records use South African provinces and ZAR-denominated sales values. Revenue, costs and profit are illustrative fields generated for this project.

## 🔍 Analysis and Data Visualisations

The dashboard includes **12 different visualisations**:

| # | 📊 Visualisation | 🎯 Analytical Focus |
|---|---|---|
| 1️⃣ | Monthly Revenue Trend | Revenue movement over time |
| 2️⃣ | Revenue by Province | Geographic sales comparison |
| 3️⃣ | Revenue by Category | Product category performance |
| 4️⃣ | Top 10 Products by Units Sold | Best-selling products by quantity |
| 5️⃣ | Revenue Share by Sales Channel | Contribution of each sales channel |
| 6️⃣ | Orders by Payment Method | Payment method distribution |
| 7️⃣ | Revenue by Customer Type | Revenue by customer segment |
| 8️⃣ | Orders by Day of Week | Weekly ordering patterns |
| 9️⃣ | Monthly Estimated Profit | Estimated profitability over time |
| 🔟 | Revenue by Quarter | Quarterly revenue comparison |
| 1️⃣1️⃣ | Discount Rate vs Average Profit | Relationship between discounts and average profit |
| 1️⃣2️⃣ | Order Revenue Distribution | Distribution of transaction values |

## 🖼️ Dashboard Preview

The Python script generates `ecommerce_analytics_dashboard.png` in the project folder.

![South African E-Commerce Sales Analytics Dashboard](ecommerce_analytics_dashboard.png)

## 📁 Project Structure

```text
e-Commerce Visualisation/
├── ecommerce_visualisation.py
├── south_african_ecommerce_analytics.csv
├── ecommerce_analytics_dashboard.png
└── README.md
```

## 🚀 Getting Started

### 1️⃣ Clone the Repository

```powershell
git clone https://github.com/Yolisaq/South_African_ecommerce_visualisation_analytics.git
cd South_African_ecommerce_visualisation_analytics
```

### 2️⃣ Create and Activate a Virtual Environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3️⃣ Install Dependencies

```powershell
python -m pip install pandas matplotlib
```

### 4️⃣ Run the Project

```powershell
python ecommerce_visualisation.py
```

The script saves the dashboard image, displays the charts and prints a business intelligence summary in the terminal.

## 📤 Project Output

- 🖼️ `ecommerce_analytics_dashboard.png` – Generated dashboard containing the 12 visualisations.
- 📋 **Terminal Report** – Summary statistics and analytical results printed by the script.

## 🎯 Skills Demonstrated

- 📥 Data loading and validation
- 🧹 Data cleaning and preparation
- 🔍 Exploratory Data Analysis (EDA)
- 🐼 Grouping and aggregation with Pandas
- 💰 Revenue and estimated profit analysis
- 🛍️ Customer and product performance analysis
- 📅 Time-based analysis
- 📊 Data visualisation with Matplotlib
- 💡 Business intelligence reporting

## ⚠️ Limitations

This project uses simulated transaction data. Estimated costs and profits are illustrative and are not audited financial results. The analysis should not be used to make claims about actual South African e-commerce market performance.

## 👨‍💻 Author

**Yolisa Qadi**

🔗 GitHub Profile: [@Yolisaq](https://github.com/Yolisaq)

📂 Project Repository: [South African E-Commerce Sales Analytics](https://github.com/Yolisaq/South_African_ecommerce_visualisation_analytics)

---

⭐ If you find this project useful, feel free to explore the repository and follow my GitHub profile.

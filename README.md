# 📊 Sales & Revenue Analysis Dashboard

An interactive Sales & Revenue Analysis Dashboard developed using Python to analyze business performance, monitor revenue, track profitability, and understand customer and product trends.

## 🚀 Project Overview

The Sales & Revenue Analysis Dashboard helps businesses understand their sales performance through interactive visualizations and key performance indicators (KPIs).

The dashboard allows users to filter sales data by year, region, and category to explore business performance and identify useful insights.

## 🎯 Project Objectives

- Analyze total sales and revenue.
- Monitor business profitability.
- Identify top-performing products and customers.
- Compare sales across different regions.
- Analyze monthly sales and profit trends.
- Support data-driven business decisions.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Plotly | Interactive data visualization |
| Streamlit | Dashboard development |
| SQLite | Database management |
| VS Code | Development environment |
| GitHub | Project hosting and version control |

## ✨ Dashboard Features

### 1. Key Performance Indicators (KPIs)
- Total Sales
- Total Profit
- Total Orders
- Total Customers
- Total Quantity
- Profit Margin

### 2. Sales Analysis
- Monthly Sales Trend
- Monthly Profit Trend
- Sales by Category

### 3. Regional Analysis
- Profit by Region
- Regional sales performance

### 4. Product Analysis
- Top 5 Products by Sales
- Product performance analysis

### 5. Customer Analysis
- Top 5 Customers by Sales
- Customer purchasing performance

### 6. Interactive Filters
- Year
- Region
- Category

## 📂 Project Structure

```text
Sales-Revenue-Analysis/
│
├── Dataset/
│   └── SampleSuperstore.csv
│
├── Screenshots/
│
├── app.py
├── data_cleaning.py
├── analysis.py
├── database.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 📊 Dataset

**Dataset:** Sample Superstore Dataset

The dataset contains sales transaction information, including:

- Order ID
- Order Date
- Customer ID
- Customer Name
- Product Name
- Category
- Sub-Category
- Region
- Sales
- Profit
- Quantity
- Discount

Original dataset source:

https://www.kaggle.com/datasets/vivek468/superstore-dataset-final

## ⚙️ Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Sales-Revenue-Analysis.git
```

### Step 2: Open the project folder

```bash
cd Sales-Revenue-Analysis
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the dashboard

```bash
python -m streamlit run app.py
```

The dashboard will open in your browser.

Local URL:

http://localhost:8501

## 🗄️ Database

SQLite is used to store the cleaned sales dataset in a database table named `sales`.

The database is created automatically when the dashboard runs.

## 📈 Business Insights

The dashboard can help identify:

- Which product category generates the highest sales.
- Which region contributes the most profit.
- Which products perform best.
- Which customers contribute the most revenue.
- How sales change over time.

Actual findings should be added after analyzing the dataset.

## 📸 Dashboard Screenshots

Add your dashboard screenshots to the `Screenshots` folder.

Example:

```markdown
![Sales Dashboard](Screenshots/dashboard.png)
```

## 🔮 Future Enhancements

- Add sales forecasting using Machine Learning.
- Implement customer segmentation.
- Add advanced profit and loss analysis.
- Deploy the dashboard online.
- Add downloadable filtered reports.

## 👩‍💻 Author

**Chandana**

GitHub: https://github.com/Godha-Chandana1006

## ⭐ Acknowledgement

Thanks to the creators of the Sample Superstore dataset for providing data for this project.

---

**If you find this project useful, consider giving it a star!** ⭐

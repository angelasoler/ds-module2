# DS Module 2: Data Visualization

**Training Piscine Data Science - Module 2**

This module focuses on learning data visualization techniques and customer segmentation through progressive exercises using real e-commerce data.

## 📋 Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Quick Start](#quick-start)
- [Exercises](#exercises)
- [Makefile Commands](#makefile-commands)
- [Project Structure](#project-structure)
- [Technologies](#technologies)

## 🎯 Overview

This module teaches fundamental data analysis and visualization concepts:

1. **Data Visualization** - Pie charts, line charts, bar charts, box plots
2. **Statistical Analysis** - Descriptive statistics, quartiles, outliers
3. **Time-Series Analysis** - Trends, seasonality, patterns
4. **Customer Segmentation** - RFM analysis and K-means clustering
5. **Business Intelligence** - Actionable insights for marketing campaigns

## 📦 Prerequisites

### Required
- **Module 1 completed** - Data warehouse must be set up with `customers_clean` table
- **PostgreSQL database running** - Contains October 2022 - February 2023 data
- **Python 3.7+** - With pip package manager

### Python Libraries
All dependencies can be installed via the Makefile:
```bash
make install
```

Manual installation:
```bash
pip install jupyter jupyterlab psycopg2-binary pandas matplotlib seaborn numpy scikit-learn scipy
```

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install jupyter jupyterlab psycopg2-binary pandas matplotlib seaborn numpy scikit-learn scipy
```

### 2. Update Database Credentials
Edit the database configuration in each notebook (usually Cell 2 or 3):
```python
DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'piscineds',    # Your database name
    'user': 'your_username',     # Your username
    'password': 'your_password'  # Your password
}
```

### 3. Start Jupyter Lab
```bash
# From the ds-module2 directory
jupyter lab

# Or open specific notebooks
jupyter notebook ex00/pie.ipynb
jupyter notebook ex01/chart.ipynb
jupyter notebook ex02/mustache.ipynb
jupyter notebook ex03/Building.ipynb
```

### 4. Run the Notebooks
Open any exercise notebook and:
1. Update database credentials (Cell 2 or 3)
2. Run all cells: `Cell > Run All` or press `Shift + Enter` on each cell
3. View generated visualizations

## 📊 Exercises

### Exercise 00: American apple Pie
**File**: `ex00/pie.ipynb`
**Objective**: Create a pie chart showing event type distribution
**Concepts**: User behavior analysis, event tracking

**Output**: Pie chart showing view/cart/purchase/remove_from_cart distribution

---

### Exercise 01: Initial Data Exploration
**File**: `ex01/chart.ipynb`
**Objective**: Create 3 time-series charts analyzing purchase trends
**Concepts**: Time-series analysis, trends, seasonality

**Outputs**:
1. Line chart - Daily customer counts
2. Bar chart - Monthly revenue
3. Area chart - Average spend per customer

---

### Exercise 02: My Beautiful Mustache
**File**: `ex02/mustache.ipynb`
**Objective**: Statistical analysis with box plots
**Concepts**: Descriptive statistics, quartiles, outliers, IQR method

**Outputs**:
1. Descriptive statistics table
2. Box plot - Individual item prices
3. Box plot - Average basket prices

---

### Exercise 03: Highest Building
**File**: `ex03/Building.ipynb`
**Objective**: Create bar charts for frequency distribution
**Concepts**: Customer value segmentation, purchase behavior

**Outputs**:
1. Bar chart - Customer frequency bins
2. Bar chart - Customer spending bins

---

### Exercise 04: Elbow Method
**File**: `ex04/elbow.ipynb`
**Objective**: Determine optimal K for clustering
**Concepts**: Elbow method, WCSS, K-means optimization

**Outputs**:
1. Elbow curve showing optimal number of clusters
2. Comprehensive RFM distribution analysis

---

### Exercise 05: Clustering
**File**: `ex05/Clustering.ipynb`
**Objective**: Customer segmentation using K-means
**Concepts**: RFM analysis, clustering, business labeling

**Outputs**:
1. Customer segment visualization (bar chart)
2. 2D scatter plot (Recency vs Frequency)
3. 3D RFM space visualization
4. Customer segments CSV export
5. Marketing recommendations per segment

---

## 🔍 Running Exercises

### Exercise 00-03 (Jupyter Notebooks)
```bash
# Open individual notebooks
jupyter notebook ex00/pie.ipynb
jupyter notebook ex01/chart.ipynb
jupyter notebook ex02/mustache.ipynb
jupyter notebook ex03/Building.ipynb

# Or start Jupyter Lab and navigate to notebooks
jupyter lab
```

### Exercise 04-05 (Jupyter Notebooks)
```bash
# Open individual notebooks
jupyter notebook ex04/elbow.ipynb
jupyter notebook ex05/Clustering.ipynb
```

### Cleaning Generated Files
```bash
# Remove generated visualizations
rm -f ex*/*.png ex*/*.csv

# Remove Jupyter checkpoints
find . -type d -name ".ipynb_checkpoints" -exec rm -rf {} + 2>/dev/null
```

## 📁 Project Structure

```
ds-module2/
├── README.md             # This file
├── CLAUDE.md             # AI assistant guide
├── en.subject.pdf        # Project instructions
│
├── ex00/                 # Exercise 00: Pie Chart
│   ├── pie.ipynb         # Jupyter notebook
│   ├── pie_chart.png     # Generated output
│   └── README.md         # Exercise documentation
│
├── ex01/                 # Exercise 01: Time Series
│   ├── chart.ipynb
│   ├── chart1_customers_per_day.png
│   ├── chart2_monthly_sales.png
│   ├── chart3_avg_spend_per_customer.png
│   └── README.md
│
├── ex02/                 # Exercise 02: Box Plots
│   ├── mustache.ipynb
│   ├── boxplot_individual_prices.png
│   ├── boxplot_basket_prices.png
│   ├── boxplot_comparison.png
│   └── README.md
│
├── ex03/                 # Exercise 03: Bar Charts
│   ├── Building.ipynb
│   ├── barchart_frequency.png
│   ├── barchart_spending.png
│   ├── barchart_combined_analysis.png
│   └── README.md
│
├── ex04/                 # Exercise 04: Elbow Method
│   ├── elbow.ipynb       # Jupyter notebook
│   ├── elbow_plot.png
│   ├── elbow_analysis.png
│   └── README.md
│
└── ex05/                 # Exercise 05: Clustering
    ├── Clustering.ipynb  # Jupyter notebook
    ├── cluster_size.png
    ├── scatter_recency_frequency.png
    ├── scatter_3d_rfm.png
    ├── customer_segments.csv
    └── README.md
```

## 🔧 Technologies

### Languages & Tools
- **Python 3.7+** - Primary programming language
- **Jupyter Notebook/Lab** - Interactive development environment
- **PostgreSQL** - Database (from Module 1)
- **Make** - Build automation

### Python Libraries

#### Data Manipulation
- **pandas** - Data analysis and manipulation
- **numpy** - Numerical computing

#### Visualization
- **matplotlib** - Core plotting library
- **seaborn** - Statistical visualization

#### Machine Learning
- **scikit-learn** - K-means clustering, preprocessing
- **scipy** - Scientific computing

#### Database
- **psycopg2** - PostgreSQL adapter

## 💡 Key Concepts

### RFM Analysis
Customer segmentation framework:
- **Recency**: Days since last purchase
- **Frequency**: Number of purchases
- **Monetary**: Total spending

### K-means Clustering
Unsupervised learning algorithm that:
- Groups similar customers together
- Minimizes within-cluster variance
- Enables targeted marketing campaigns

### Customer Segments (Example)
- **New Customers**: Welcome campaigns
- **Inactive**: Win-back offers
- **Loyal (Gold/Silver/Platinum)**: Rewards programs

## 📝 Notes

### Database Connection
All exercises require connection to Module 1 database. Ensure:
1. PostgreSQL is running
2. `customers_clean` table exists
3. Data includes October 2022 - February 2023
4. Database credentials are updated in notebooks

### Data Filtering
Most exercises filter for `event_type = 'purchase'` to analyze completed transactions.

### Currency
All prices are in **Altairian Dollars (AD)** (fictional currency for the project).

## 🎓 Learning Objectives

By completing this module, you will:
- ✅ Master various data visualization techniques
- ✅ Perform statistical analysis and outlier detection
- ✅ Analyze time-series data for trends and patterns
- ✅ Implement K-means clustering from scratch
- ✅ Apply RFM analysis for customer segmentation
- ✅ Translate technical insights to business strategies
- ✅ Create actionable marketing campaign recommendations

## 🤝 Contributing

This is a pedagogical project. Focus on understanding concepts rather than just completing exercises.

## 📄 License

Educational project for 42 School Data Science Piscine.

---

**Happy Data Visualizing! 📊✨**

# Exercise 02: My Beautiful Mustache

## Objective
Perform statistical analysis and create box plots to understand price distributions.

## Description
This exercise uses descriptive statistics and box plots to analyze:
1. Distribution of individual purchase prices
2. Distribution of average basket prices per customer
3. Outlier detection and quartile analysis

Box plots (also called box-and-whisker plots) are excellent for visualizing:
- Central tendency (median)
- Spread (quartiles and IQR)
- Outliers
- Data skewness

## Prerequisites
1. Module 1 database running with `customers_clean` table
2. Purchase event data
3. Jupyter Notebook or JupyterLab installed
4. Python libraries: psycopg2, pandas, matplotlib, seaborn, numpy

## Expected Outputs

### 1. Descriptive Statistics (Console Output)
The script prints comprehensive statistics including:
- **count**: Number of purchase records
- **mean**: Average price
- **std**: Standard deviation
- **min**: Minimum price
- **25% (Q1)**: First quartile
- **50% (median)**: Second quartile (median)
- **75% (Q3)**: Third quartile
- **max**: Maximum price
- **IQR**: Interquartile range (Q3 - Q1)
- **Outlier analysis**: Using IQR method

Reference values from subject:
- mean: ~5.58
- median: ~3.33
- max: ~327.78
- min: ~-79.37 (negative prices = returns/refunds)

### 2. Box Plot: Individual Item Prices
Shows the distribution of all purchase prices:
- Blue box representing IQR
- Red median line
- Whiskers showing data range
- Red dots for outliers

### 3. Box Plot: Average Basket Price Per User
Shows the distribution after aggregating by user:
- Green box representing IQR
- Dark green median line
- Shows typical customer spending patterns
- Smooths out individual item variability

### 4. Comparison Plot (Bonus)
Side-by-side visualization comparing both distributions

## Setup

### Install Dependencies
```bash
pip install jupyter psycopg2-binary pandas matplotlib seaborn numpy
```

### Start Jupyter
```bash
# From ex02 directory
jupyter notebook mustache.ipynb

# Or use JupyterLab
jupyter lab mustache.ipynb
```

## Configuration

Edit database credentials in the Jupyter notebook (Cell 3):
```python
DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'piscineds',
    'user': 'lnascime',
    'password': '1234'
}
```

## Usage

1. Open the notebook: `jupyter notebook mustache.ipynb`
2. Update database credentials in Cell 3
3. Run all cells: `Cell > Run All` or `Shift + Enter` on each cell

### Expected Output Files:
1. `boxplot_individual_prices.png` - Box plot of all purchase prices
2. `boxplot_basket_prices.png` - Box plot of user average prices
3. `boxplot_comparison.png` - Side-by-side comparison (bonus)

## Understanding Box Plots

```
    Maximum (not outlier)
          ↓
         ─┬─
          │    ← Whisker
    Q3 ┌──┴──┐
       │     │ ← Box (IQR)
  Med  ├─────┤ ← Median line (Q2)
       │     │
    Q1 └──┬──┘
          │    ← Whisker
         ─┴─
          ↑
    Minimum (not outlier)

    • • •  ← Outliers
```

### Key Components:
- **Box**: Contains middle 50% of data (Q1 to Q3)
- **Median line**: Middle value (50th percentile)
- **Whiskers**: Extend to 1.5 × IQR from quartiles
- **Outliers**: Points beyond whiskers

## Statistical Concepts

### Quartiles
- **Q1 (25%)**: 25% of data is below this value
- **Q2 (50%)**: Median - middle value
- **Q3 (75%)**: 75% of data is below this value

### Interquartile Range (IQR)
```
IQR = Q3 - Q1
```
Measures spread of middle 50% of data. More robust than standard deviation against outliers.

### Outlier Detection
Using IQR method:
```
Lower bound = Q1 - 1.5 × IQR
Upper bound = Q3 + 1.5 × IQR
```
Values outside these bounds are considered outliers.

## Key Insights to Look For

### Individual Prices Box Plot
- **Price range**: Typical item costs
- **Outliers**: Expensive luxury items or bulk purchases
- **Negative prices**: Returns/refunds
- **Median vs Mean**: Skewness indicator

### Basket Prices Box Plot
- **Customer spending patterns**: Typical basket value
- **High-value customers**: Upper outliers
- **Budget shoppers**: Lower quartile
- **Distribution shape**: Symmetric or skewed?

### Comparison
- Individual prices more variable than basket averages
- Averaging reduces outlier impact
- Customer segmentation opportunity

## Files
- `mustache.ipynb` - Jupyter notebook with all code and analysis
- `boxplot_individual_prices.png` - Generated box plot
- `boxplot_basket_prices.png` - Generated box plot
- `boxplot_comparison.png` - Comparison visualization
- `README.md` - This file

## Troubleshooting

### Negative Prices
Negative values are valid and represent:
- Product returns
- Refunds
- Price adjustments
- Canceled orders

Don't filter them out - they're part of the business reality.

### Too Many Outliers
Box plots are designed to show outliers. If you see many:
- This is expected for price data (luxury items, bulk orders)
- Outliers ≠ errors (they're valid data points)
- Consider log scale for visualization if extreme

### Empty Plots
```bash
# Verify purchase data exists
docker exec -it ds_module1_postgres psql -U dataeng -d ds_module1 -c \
  "SELECT COUNT(*) FROM customers_clean WHERE event_type = 'purchase';"
```

## Concepts Learned
- Descriptive statistics (mean, median, std, quartiles)
- Box plot interpretation
- Outlier detection (IQR method)
- Distribution analysis
- Data aggregation by user
- Understanding skewness
- Difference between individual vs aggregated distributions

# Exercise 01: Initial Data Exploration

## Objective
Create 3 time-series charts analyzing purchase data from October 2022 to February 2023.

## Description
This exercise performs time-series analysis on purchase events to identify trends, patterns, and anomalies in customer behavior and sales performance.

### Three Required Visualizations:

1. **Line Chart**: Number of customers making purchases per day
   - Shows daily purchase count trends
   - Helps identify peak shopping days and patterns

2. **Bar Chart**: Total sales by month (in Altairian Dollars)
   - Monthly revenue aggregation
   - Reveals seasonality and growth trends

3. **Area Chart**: Average spend per customer over time
   - Shows typical customer spending patterns
   - Includes 7-day rolling average for trend smoothing

## Prerequisites
1. Module 1 database running with `customers_clean` table
2. Purchase data from October 2022 to February 2023
3. Jupyter Notebook or JupyterLab installed
4. Python libraries: psycopg2, pandas, matplotlib, seaborn, numpy

## Setup

### Install Dependencies
```bash
pip install jupyter psycopg2-binary pandas matplotlib seaborn numpy
```

### Start Jupyter
```bash
# From ex01 directory
jupyter notebook chart.ipynb

# Or use JupyterLab
jupyter lab chart.ipynb
```

## Configuration

Edit the database credentials in the Jupyter notebook (Cell 2):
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

1. Open the notebook: `jupyter notebook chart.ipynb`
2. Update database credentials in Cell 2
3. Run all cells: `Cell > Run All` or `Shift + Enter` on each cell

### Expected Output:
Three PNG files will be generated:
1. `chart1_customers_per_day.png` - Line chart of daily customers
2. `chart2_monthly_sales.png` - Bar chart of monthly revenue
3. `chart3_avg_spend_per_customer.png` - Area chart of average spending

The notebook will display:
- Database connection status
- Data statistics and visualizations
- Summary statistics for each chart

## Key Insights to Look For

### Chart 1: Customers Per Day
- **Patterns**: Weekly cycles (weekends vs weekdays)
- **Anomalies**: Unusual spikes or drops
- **Trends**: Growing or declining customer base over time

### Chart 2: Monthly Sales
- **Seasonality**: Holiday shopping effects
- **Growth**: Month-over-month revenue changes
- **February data**: Should be included (critical per project requirements)

### Chart 3: Average Spend
- **Stability**: Consistent spending or high volatility
- **Trends**: Increasing/decreasing customer value
- **Outliers**: Days with unusually high/low average spending

## Data Filtering
All charts use **only purchase events**:
```sql
WHERE event_type = 'purchase'
  AND event_time >= '2022-10-01'
  AND event_time < '2023-03-01'
```

This filters out:
- view events
- cart events
- remove_from_cart events

## Files
- `chart.ipynb` - Jupyter notebook with all code and analysis
- `chart1_customers_per_day.png` - Generated line chart
- `chart2_monthly_sales.png` - Generated bar chart
- `chart3_avg_spend_per_customer.png` - Generated area chart
- `README.md` - This file

## Troubleshooting

### Database Connection Issues
```bash
# Check if Module 1 database is running
docker ps | grep postgres

# If not running, start Module 1 database
cd ../../ds-module1/ex00
./start.sh
```

### No Purchase Data
```bash
# Verify purchase events exist
docker exec -it ds_module1_postgres psql -U dataeng -d ds_module1 -c \
  "SELECT COUNT(*) FROM customers_clean WHERE event_type = 'purchase';"
```

### Missing February Data
The project emphasizes including February 2023 data:
- Check Module 1 data pipeline includes February
- Verify date range: 2022-10-01 to 2023-02-28

### Empty Charts
- Ensure `customers_clean` table has data
- Check event_type column contains 'purchase' values
- Verify event_time column has proper datetime format

## Technical Notes

### Time-Series Processing
- Dates extracted using pandas datetime operations
- Daily aggregations group by date
- Monthly aggregations use period grouping
- Rolling averages smooth daily volatility

### Chart Styling
- Color palette chosen for clarity and distinction
- Grid lines aid readability
- Value labels on bar chart for exact amounts
- Tight layout prevents label cutoff

## Concepts Learned
- Time-series data analysis
- Daily and monthly aggregations
- Rolling averages for trend analysis
- Multiple chart types (line, bar, area)
- Purchase pattern identification
- Seasonality detection
- Customer behavior trends

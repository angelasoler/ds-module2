# Exercise 00: American apple Pie

## Objective
Create a pie chart showing the distribution of event types from the Module 1 database.

## Description
This exercise analyzes user behavior on the e-commerce site by visualizing the distribution of different event types:
- **view**: Users viewing products
- **cart**: Users adding items to cart
- **purchase**: Users completing purchases
- **remove_from_cart**: Users removing items from cart

## Prerequisites
1. Module 1 database must be running with `customers_clean` table
2. Database should contain data from October 2022 to February 2023
3. Jupyter Notebook or JupyterLab installed
4. Python libraries: psycopg2, pandas, matplotlib, seaborn

## Setup

### Install Dependencies
```bash
pip install jupyter psycopg2-binary pandas matplotlib seaborn
```

### Start Jupyter
```bash
# From ex00 directory
jupyter notebook pie.ipynb

# Or use JupyterLab
jupyter lab pie.ipynb
```

## Configuration

Edit the database credentials in the Jupyter notebook (Cell 2):
```python
DB_CONFIG = {
    'host': 'localhost',      # Database host
    'port': 5432,             # Database port
    'database': 'piscineds',  # Your database name
    'user': 'lnascime',       # Your username
    'password': '1234'        # Your password
}
```

## Usage

1. Open the notebook: `jupyter notebook pie.ipynb`
2. Update database credentials in Cell 2
3. Run all cells: `Cell > Run All` or `Shift + Enter` on each cell

### Expected Output:
- Event statistics displayed in the notebook
- Pie chart visualization
- Generated file: `pie_chart.png` saved to disk

### Expected Results:
The pie chart should show approximate distribution:
- view: ~46-47%
- cart: ~27-28%
- remove_from_cart: ~19-20%
- purchase: ~6-7%

## Files
- `pie.ipynb` - Jupyter notebook with all code and explanations
- `pie_chart.png` - Generated visualization (after running notebook)
- `README.md` - This file

## Troubleshooting

### Database Connection Issues
```bash
# Check if Module 1 database is running
docker ps | grep postgres

# If not running, start Module 1 database:
cd ../../ds-module1/ex00
./start.sh
```

### Verify Table Exists
```bash
# Connect to database and check table
docker exec -it ds_module1_postgres psql -U dataeng -d ds_module1 -c "SELECT COUNT(*) FROM customers_clean;"
```

### No Data in Chart
- Verify `customers_clean` table has data
- Check date range includes February 2023
- Ensure Module 1 data pipeline completed successfully

## Concepts Learned
- Database connectivity with PostgreSQL
- Data aggregation and grouping
- Pie chart visualization with Matplotlib
- Understanding user behavior patterns
- Event type distribution analysis

from pathlib import Path
import sales_utils as su

DATA = Path(__file__).parent        # folder that holds sales.csv

sales = su.load_sales(DATA / "sales.csv")
print(sales)
print(su.total_by_product(sales))
print("Best seller : ", su.best_seller(sales))

# - When is the self-test printed? 
#    Only when you run sales_utils.py itself, not when the main script imports it.
# - Module moved to another folder? 
#    ModuleNotFoundError: No module named 'sales_utils', because Python can't find the file.
# - Why use a module? 
#   The code is reusable, the main script stays short, bugs are fixed in one place, and the functions can be tested separately.

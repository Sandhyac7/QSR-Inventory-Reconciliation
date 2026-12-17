
from stock_reporting import log

from stock_validation.check import InventoryAudit

def main_function():             #inventory management module

    audit = InventoryAudit("inventory_management/items.csv")

    audit.transaction_error("stock_reporting/transactions.csv")


if __name__ == "__main__":
    main_function()

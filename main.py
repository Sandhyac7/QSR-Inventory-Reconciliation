
import os
from stock_reporting import log
from stock_validation.check import InventoryAudit


def main_function():

    items_file = os.getenv(
        "ITEMS_FILE",
        "inventory_management/items.csv"
    )

    transactions_file = os.getenv(
        "TRANSACTIONS_FILE",
        "stock_reporting/transactions.csv"
    )

    audit = InventoryAudit(items_file)

    audit.transaction_error(transactions_file)


if __name__ == "__main__":
    main_function()

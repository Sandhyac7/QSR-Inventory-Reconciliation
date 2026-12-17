
import logging #logging configuration for inventory audit operations

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s",
    handlers=[
        logging.FileHandler("store_audit.log", mode="w"),
        logging.StreamHandler(),
    ],
)

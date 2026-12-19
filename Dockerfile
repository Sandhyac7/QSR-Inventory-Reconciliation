
# Use Python base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy project files
COPY . .

# Configure environment variables
ENV APP_MODE=production
ENV ITEMS_FILE=/app/inventory_management/items.csv
ENV TRANSACTIONS_FILE=/app/stock_reporting/transactions.csv
ENV OUTPUT_DIR=/app/output

# Create output directory
RUN mkdir -p /app/output

# Execute inventory application
CMD ["python", "main.py"]

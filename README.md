
# QSR Inventory Monitoring System

## Project Overview

A Python-based inventory monitoring system
that validates stock transactions and identifies
unusual consumption and inventory mismatches.

## Technologies
- Python 3.11
- Docker
- Docker Desktop
- CSV
- Python Logging

## Build Docker Image

docker build -t qsr-inventory:v1 .

## Run Container

docker run --name qsr-inventory \
-v qsr_reports:/app/output \
qsr-inventory:v1

## Environment Variables

- APP_MODE
- ITEMS_FILE
- TRANSACTIONS_FILE
- OUTPUT_DIR

## Docker Volume

Create volume:

docker volume create qsr_reports

Run with persistent storage:

docker run --name qsr-inventory \
-v qsr_reports:/app/output \
qsr-inventory:v1

## Verify Container

docker ps -a

## View Logs

docker logs qsr-inventory

## Inspect Volumes

docker volume ls

## Remove Container

docker rm qsr-inventory

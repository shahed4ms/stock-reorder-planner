# Stock Reorder Planner

A small shop needs to decide how much stock to order while accounting for units already on the way. This Python CLI reads a CSV inventory snapshot and produces a CSV with target stock and suggested order quantities. The demo inventory is synthetic. No orders are placed.

## Skills demonstrated

Python CLI design, CSV validation, and subprocess-based integration testing.

## Run locally

Use Python 3.9 or later. No additional dependencies are needed.

    python3 reorder.py demo.csv
    python3 -m unittest -v

Sample input:

    sku,on_hand,incoming,daily_sales,lead_days,buffer
    TEA-01,12,5,6,4,4
    MUG-02,18,2,4,4,4

Output:

    sku,target_stock,order_units
    TEA-01,28,11
    MUG-02,20,0

Target stock is daily sales multiplied by lead time plus a safety buffer. The tool subtracts on-hand and incoming units and floors the recommendation at zero. An invalid row stops the run before any recommendations are printed.

## Limitations

The planner assumes stable daily sales and timely arrival of incoming units. It uses whole units and omits supplier minimums, budgets, and seasonal demand.

## Resume bullet

Built a Python CLI that calculates inventory reorder quantities from CSV snapshots and verified end-to-end that exact coverage produces a zero reorder and duplicate SKUs produce no partial report.

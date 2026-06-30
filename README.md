# Analyzing Customer Orders Using Python

Course-End Project - IIT Delhi IHFC (Professional Certificate in GenAI, ML & Intelligent Automation)

## About
A Python program that analyzes e-commerce customer orders using built-in data structures
(lists, tuples, dictionaries, sets) along with loops and conditionals. It classifies customers
by spending, finds category-wise revenue, and generates business insights.

## Files
- `customer_order_analysis.py` - main program
- `Project1_Report.pdf` - project report

## How to run
```
python customer_order_analysis.py
```
No external libraries needed. Runs on Python 3.

## What it does
1. Stores customer orders as tuples inside a list + a customer-to-products dictionary
2. Maps each product to a category and lists the unique categories
3. Calculates each customer's total spend and classifies them (high / moderate / low value)
4. Generates insights: revenue per category, unique products, electronics buyers, top 3 spenders
5. Uses set operations to find multi-category customers and common electronics+clothing buyers

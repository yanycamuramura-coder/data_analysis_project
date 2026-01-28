Data Cleaning Project - Subscription Analysis
This project processes a CSV file of subscriber data, performing cleaning, calculations for distributions and conversion rates, and generating visualizations.
Requirements

Python 3
Libraries: pandas, seaborn, matplotlib, os
Install with: pip -r requirements.txt

Files

main.py: The script that reads, cleans, analyzes the data, and creates graphs.
subscribers_list.csv: Input data file (not included; required for running the script).

How to Run

Place subscribers_list.csv in the same directory as main.py.
Execute: python main.py
Outputs include printed tables (e.g., distributions, conversion rates) and generated graphs (uncomment plt.show() to display them).

What the Code Does
Data Loading and Inspection

Loads the CSV file.
Checks for null values and duplicates.

Cleaning

Strips and capitalizes column names.
Fills missing gender values with "UKNOW".
Capitalizes string values in object columns.
Converts date columns to datetime format and calculates user ages.

Analyses

Gender: Calculates percentage distribution and conversion rates; generates bar plots.
Education: Calculates percentage distribution and conversion rates; generates bar plots.
Age Group: Bins ages into categories (Child, Teen, Adult, Senior); calculates distributions and conversion rates; generates bar plots.
Inactivity Trends: Divides logins by month phases (beginning, middle, end); groups by gender and subscription status; generates line plots.

Outputs

Printed results: Distributions, conversion rates, total subscribers, grouped data.
Graphs: Bar plots for distributions and conversions; line plots for inactivity trends.

Notes

Assumes specific date formats in the data; adjust if needed.
Script is for data processing demonstration.
Author: Yany Camuramura, Junior Analyst
Date: 25/01/2026
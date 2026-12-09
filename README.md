# PLP Capstone: Retail & E-commerce Performance (Olist)

**Author:** Natasha Adhiambo Oduor
**GitHub:** nattynatasha-gif
**Track:** A, Retail and E-commerce
**Repository:** plp-capstone-a-natasha-oduor

## Business Problem
Olist is a Brazilian online marketplace. Its Head of Marketing must decide
where the next promotion budget should go: which states and product
categories to target, and which customer segment to re-engage.

Analytical questions:
1. Which product categories and states drive revenue, and how has revenue
   trended over time?
2. Which customers are most valuable, and which are at risk of lapsing?
3. How do payment type and instalments relate to order value?
4. Do late deliveries lead to lower review scores? (statistical test)

Success criteria: name the top states and categories with their revenue
share, define customer segments with size and revenue share, test the
late-delivery effect on reviews, and give recommendations with numbers.

## Data
Brazilian E-Commerce Public Dataset by Olist (Kaggle).
- Source: PASTE YOUR KAGGLE DATASET LINK
- Licence: PASTE THE LICENCE EXACTLY AS KAGGLE SHOWS IT
- Date accessed: 6 December 2026
- Full details, table grain and the Ethics and Privacy Statement are in
  `data/README.md`.

## Key Findings
Delivered orders, Sep 2016 to Oct 2018. Revenue is item price, freight
excluded.
- **Scale:** 96,478 delivered orders, R$13.22M revenue, R$137 average order
  value.
- **Geography:** Sao Paulo, Rio de Janeiro and Minas Gerais bring 63% of
  revenue (SP alone 38%). Smaller states have larger orders (for example
  PB R$218 against SP R$125).
- **Categories:** Revenue is spread out. The top five (health_beauty,
  watches_gifts, bed_bath_table, sports_leisure, computers_accessories) make
  up about 40%.
- **Trend:** Revenue grew through 2017, peaked around November 2017 and has
  been flat since.
- **Delivery and reviews:** 8.0% of orders arrive late. Late orders average
  2.57 stars against 4.29 for on-time orders (Mann-Whitney U, p < 0.001,
  rank-biserial r = -0.55, a large effect). Review scores fall sharply once
  delivery takes more than about 3 weeks.
- **Customers:** 97% of customers ordered only once. High-spend customers
  (Champions plus high-value at-risk) are 50% of customers but 83% of
  revenue. The at-risk group is 23,003 customers with R$5.4M of past revenue
  and about a year of inactivity.

## Tools Used
Python (pandas, NumPy, matplotlib, seaborn, SciPy, openpyxl), SQL (SQLite),
Jupyter Notebooks, Looker Studio, Git and GitHub.

## Repository Structure
```
plp-capstone-a-natasha-oduor/
|-- README.md
|-- requirements.txt
|-- data/
|   `-- README.md            (source, licence, grain, ethics statement)
|-- src/
|   `-- cleaning.py          (reusable clean_data function, returns data + log)
|-- notebooks/
|   |-- 01_cleaning.ipynb    (six-dimension audit, cleaning log, SQLite load)
|   |-- 02_eda.ipynb         (univariate, bivariate, segmentation)
|   `-- 03_analysis.ipynb    (SQL results, KPI scorecard, statistical test)
|-- sql/
|   `-- queries.sql          (six commented queries)
`-- reports/
    |-- executive_summary.pdf
    |-- dashboard.png
    |-- slides.pdf
    |-- stakeholder_summary.xlsx
    `-- dashboard_data.csv
```

## How to Run
1. Clone the repository and run `pip install -r requirements.txt`.
2. Download the dataset (link and steps in `data/README.md`) and put the CSV
   files in `data/raw/`.
3. Run the notebooks in order: `01_cleaning.ipynb` (creates `data/olist.db`),
   then `02_eda.ipynb`, then `03_analysis.ipynb`.

## Dashboard
- Live dashboard: https://datastudio.google.com/reporting/5d25f8ba-31fc-460f-b21b-bcff72fcf221
- Screenshot: `reports/dashboard.png`

## Limitations
- The data is historical (2016 to 2018) and covers one marketplace.
- Late delivery is associated with lower reviews, which does not prove
  cause.
- "At risk" customers mostly bought once, long ago, because 97% of
  customers ordered only once, so frequency could not be used in the
  segmentation.
- Dashboard order counts are added up per category, so the late rate there
  is approximate.

## Author

Natasha Oduor

Junior Data Analyst | Power Learn Project

LinkedIn:https://www.linkedin.com/in/natasha-oduor-8653b331a?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app

Email:natashaoduor0@gmail.com 

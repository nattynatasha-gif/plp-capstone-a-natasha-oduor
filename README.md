# PLP Capstone: Retail & E-commerce Performance (Olist)

**Author:** Natasha Adhiambo Oduor | **GitHub:** nattynatasha-gif
**Track:** A, Retail and E-commerce | **Repository:** plp-capstone-a-natasha-oduor

## Where to find each deliverable
| Requirement | File (click to open) |
|---|---|
| Data source, licence, grain, ethics statement | [data/README.md](https://github.com/nattynatasha-gif/plp-capstone-a-natasha-oduor/blob/main/data/README.md) |
| Reusable cleaning function (returns clean data and a log) | [src/cleaning.py](https://github.com/nattynatasha-gif/plp-capstone-a-natasha-oduor/blob/main/src/cleaning.py) |
| Six-dimension audit, cleaning log, SQLite load | [notebooks/01_cleaning.ipynb](https://github.com/nattynatasha-gif/plp-capstone-a-natasha-oduor/blob/main/notebooks/01_cleaning.ipynb) |
| Structured EDA (univariate, bivariate, segmentation) | [notebooks/02_eda.ipynb](https://github.com/nattynatasha-gif/plp-capstone-a-natasha-oduor/blob/main/notebooks/02_eda.ipynb) |
| SQL results, KPI scorecard, statistical test | [notebooks/03_analysis.ipynb](https://github.com/nattynatasha-gif/plp-capstone-a-natasha-oduor/blob/main/notebooks/03_analysis.ipynb) |
| Six commented SQL queries | [sql/queries.sql](https://github.com/nattynatasha-gif/plp-capstone-a-natasha-oduor/blob/main/sql/queries.sql) |
| Executive summary | [reports/executive_summary.pdf](https://github.com/nattynatasha-gif/plp-capstone-a-natasha-oduor/blob/main/reports/executive_summary.pdf) and [.md](https://github.com/nattynatasha-gif/plp-capstone-a-natasha-oduor/blob/main/reports/executive_summary.md) |
| Dashboard screenshot and visual report | [reports/visual_report.pdf](https://github.com/nattynatasha-gif/plp-capstone-a-natasha-oduor/blob/main/reports/visual_report.pdf), [reports/visual_report.pdf](https://github.com/nattynatasha-gif/plp-capstone-a-natasha-oduor/blob/main/reports/visual_report.pdf) |
| Slides (10) | [reports/slides.pdf](https://github.com/nattynatasha-gif/plp-capstone-a-natasha-oduor/blob/main/reports/slides.pdf) |
| Stakeholder Excel summary (filterable) | [reports/stakeholder_summary.xlsx](https://github.com/nattynatasha-gif/plp-capstone-a-natasha-oduor/blob/main/reports/stakeholder_summary.xlsx) |
| Dependencies | [requirements.txt](https://github.com/nattynatasha-gif/plp-capstone-a-natasha-oduor/blob/main/requirements.txt) |

## Business Problem
Olist is a Brazilian online marketplace. Its Head of Marketing must decide where
the next promotion budget should go: which states and product categories to
target, and which customer segment to re-engage.

Analytical questions:
1. Which product categories and states drive revenue, and how has revenue trended?
2. Which customers are most valuable, and which are at risk of lapsing?
3. How do payment type and instalments relate to order value?
4. Do late deliveries lead to lower review scores? (statistical test)

Success criteria: name the top states and categories with their revenue share,
define customer segments with size and revenue share, test the late-delivery
effect on reviews, and give recommendations with numbers.

## Data
Brazilian E-Commerce Public Dataset by Olist (Kaggle).
- Source: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
- Licence: CC BY-NC-SA 4.0
- Date accessed: 6 December 2026
- Table grain and the Ethics and Privacy Statement: see `data/README.md`.

## Key Findings
Delivered orders, Sep 2016 to Oct 2018. Revenue is item price, freight excluded.
- **Scale:** 96,478 delivered orders, R$13.22M revenue, R$137 average order value.
- **Geography:** Sao Paulo, Rio de Janeiro and Minas Gerais bring 63% of revenue
  (SP alone 38%). Smaller states have larger orders (PB R$218 against SP R$125).
- **Categories:** Revenue is spread out. The top five (health_beauty,
  watches_gifts, bed_bath_table, sports_leisure, computers_accessories) make up
  about 40%.
- **Trend:** Revenue grew through 2017, peaked around November 2017 and has been
  flat since.
- **Delivery and reviews:** 8.0% of orders arrive late. Late orders average 2.57
  stars against 4.29 on time (Mann-Whitney U, p < 0.001, rank-biserial
  r = -0.55, a large effect).
- **Customers:** 97% of customers ordered only once. High-spend customers
  (Champions plus high-value at-risk) are 50% of customers but 83% of revenue.
  The at-risk group is 23,003 customers with R$5.4M of past revenue.

## Data preparation (src/cleaning.py)
`clean_data(tables)` takes the seven raw tables and returns `(clean_tables, log)`.
Each decision from the six-dimension audit is one step and one row in the log:
| Dimension | Issue found | Decision |
|---|---|---|
| Completeness | 8 delivered orders with no delivery date; 610 products with no category | Flag the 8; label categories "unknown" |
| Uniqueness | 814 reused review IDs; 547 orders with several reviews | Keep the latest review per order (551 rows removed) |
| Validity | 11 invalid payments (not_defined, zero instalments, value <= 0) | Flag and exclude from payment analysis |
| Consistency | Dates stored as text; misspelled columns; 2 categories missing English names | Convert, rename, add translations |
| Accuracy | No delivery before purchase, no negative prices | Passed |
| Timeliness | Data ends Oct 2018 | Stated as a limitation |

## SQL analysis (sql/queries.sql)
| Query | Question | Technique |
|---|---|---|
| Q1 | Which categories drive revenue? | JOIN across 3 tables and a window function (SUM OVER) |
| Q2 | Which states drive revenue? | GROUP BY with HAVING (states with 500+ orders) |
| Q3 | Monthly revenue and growth | Window function (LAG) |
| Q4 | How do payment types differ? | JOIN and GROUP BY |
| Q5 | Do late deliveries get lower reviews? | JOIN with CASE and GROUP BY |
| Q6 | How many orders per customer? | CTE and window function (SUM(COUNT) OVER) |

## Dashboard
- Live dashboard: https://datastudio.google.com/reporting/5d25f8ba-31fc-460f-b21b-bcff72fcf221
- Backup: [reports/visual_report.pdf](https://github.com/nattynatasha-gif/plp-capstone-a-natasha-oduor/blob/main/reports/visual_report.pdf)

![Dashboard](reports/visual_report.pdf)

**How the design follows the Week 4 principles:**
- **One message per chart:** each chart has a title that states its message.
- **Clear hierarchy:** KPI cards on top, the monthly trend next, then the two
  breakdowns (category and state).
- **Right chart for the question:** a line for the trend, bars for rankings.
- **Restrained colour:** one navy for revenue, with orange used only to
  highlight the problem (late deliveries).
- **Interactivity:** a state filter lets a stakeholder isolate any market.
- **Honest scope:** the dashboard covers Jan 2017 to Aug 2018, so its revenue
  total is slightly below the full-period figure above.

## Tools Used
Python (pandas, NumPy, matplotlib, seaborn, SciPy, openpyxl), SQL (SQLite),
Jupyter Notebooks, Looker Studio, Git and GitHub.

## How to Run
1. Clone the repository and run `pip install -r requirements.txt`.
2. Download the dataset (see `data/README.md`) and put the CSV files in `data/raw/`.
3. Run the notebooks in order: `01_cleaning.ipynb` (creates `data/olist.db`),
   then `02_eda.ipynb`, then `03_analysis.ipynb`.

## Limitations
- The data is historical (2016 to 2018) and covers one marketplace.
- Late delivery is associated with lower reviews, which does not prove cause.
- "At risk" customers mostly bought once, long ago, because 97% of customers
  ordered only once, so frequency could not be used in the segmentation.
- Dashboard order counts add up per category, so the late rate there is approximate.

## Author
Natasha Adhiambo Oduor, Junior Data Analyst | Power Learn Project
LinkedIn: https://www.linkedin.com/in/natasha-oduor-8653b331a
Email: natashaoduor0@gmail.com

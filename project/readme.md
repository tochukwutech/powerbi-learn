# Supermarket Sales Dashboard — Project Summary

**Dataset:** Supermarket sales data (1,000 transactions) sourced from Kaggle, covering two branches across three cities.

## Process

1. **Extraction** — Built a Python script using the Kaggle API to programmatically download and unzip the dataset.
2. **Cleaning & validation** — Used pandas to check for missing values, duplicates, inconsistent categorical entries, and outliers. Confirmed the dataset was clean with no nulls or duplicates; verified total_price calculations and flagged high-value transactions as legitimate rather than data errors.
3. **Analysis** — Ran exploratory analysis in pandas (revenue by branch, product category, and customer segment) before modeling the same data in Power BI.
4. **Visualization** — Built an interactive Power BI dashboard with KPI cards, category breakdowns, and slicers for city, customer type, and product category.

## Key findings

- Total revenue across the dataset: ₦118.58K over 1,000 transactions (avg. sale value: ₦118.58)
- **Branch A outperforms Branch B**, generating roughly 60% more revenue
- **Personal Care** is the top-performing product category by revenue, followed by Fruits and Beverages
- **Shampoo** and **Orange Juice** are the best-selling products by quantity
- Sales are fairly balanced by gender (54.24% male, 45.76% female), suggesting no strong gender skew in purchasing behavior
- Member vs. Normal customer segments show comparable transaction volumes, useful for evaluating loyalty program impact

## Tools used
Python (pandas, Kaggle API), Power BI (DAX measures, interactive slicers)

## Design decisions

**Why Python for cleaning, rather than Power BI's Power Query:**
Power Query can handle cleaning, but pandas was chosen here for a few reasons:

- **Precision and transparency** — pandas commands like `.isnull().sum()`, `.duplicated().sum()`, and `.unique()` give an explicit, reviewable record of exactly what was checked and what the results were, rather than a sequence of GUI clicks that are harder to audit later.
- **Speed of iteration** — checking twelve columns for unique values, nulls, and ranges is faster to script once in pandas than to click through column-by-column in Power Query's interface.
- **Portability of the skill** — the same cleaning logic in a `.py` script can be reused on any future dataset regardless of whether it ends up in Power BI, a different BI tool, or a plain analysis — it isn't locked into one platform.
- **Separation of concerns** — cleaning happened once, upfront, as its own verifiable step. Power BI's role was then purely to model and visualize already-trusted data, rather than mixing cleaning logic into the reporting layer.

**Why a flat table instead of a star schema:**
A star schema (splitting the flat CSV into fact and dimension tables) is generally the better practice for BI modeling, and was deliberately considered. A flat single-table model was used instead here because:

- **Dataset size and shape didn't warrant it** — with only 1,000 rows and a handful of low-cardinality categorical columns (2 branches, 3 cities, 5 product categories), a flat table performs identically to a modeled one; the performance and maintainability benefits of a star schema mainly show up with larger, more complex, or multi-table datasets.
- **No repeated dimension data across multiple fact tables** — star schemas earn their value when the same dimension (e.g. a product or customer table) needs to join against several different fact tables. Here, everything lives in a single transactional table, so there was nothing to normalize out.
- **Trade-off acknowledged** — this was a conscious choice for this dataset's scale, not a knowledge gap. A star schema was used in a prior sprint on a different dataset, and would be the default choice again for a larger or multi-table dataset going forward.
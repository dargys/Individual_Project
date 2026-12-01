# Payment Support

A Streamlit demonstration for a customer-support manager with a limited contact capacity. Select 500 customers by default, inspect a ranked list, and open an April–September payment history. A separate evaluation page compares model-guided and random selection at the chosen capacity.

## Run locally

Use Python 3.12 or later. Open a terminal in this project folder. On Windows with PowerShell, create an environment if needed and install the app dependencies.

```powershell
py -3.12 -m venv .venv (creates the enviroment)
.\.venv\Scripts\python.exe -m pip install -r requirements.txt (install the dependencies for running the project)
.\.venv\Scripts\python.exe -m pip install -r requirements-app.txt (install the dependencies for the app)
.\.venv\Scripts\python.exe -m streamlit run app.py
```

If the project environment already exists, start with the installation command. Streamlit prints the local address, usually `http://localhost:8501`.

## Data and model

The app first looks for `data/raw/credit_card_clients.csv`. When that local file is absent, it reads the same official UCI CSV over the internet into memory. The app preserves source files. The first load fits the agreed pipeline, computes the scores, and caches the resulting demo tables in memory. Later interactions reuse those tables. Restarting the server or changing a local source file recreates the cache.

- Source data has 30,000 anonymised Taiwanese credit-card customer records, with history from April to September 2005.
- The stratified 80/20 split uses `random_state=42`.
- The final model fits on 24,000 development customers and scores the 6,000 held-out customers.
- The model uses 19 financial/payment predictors. Category indicators preserve undocumented repayment codes as distinct values.
- Random Forest uses 200 trees, `min_samples_leaf=5`, and `random_state=42`, matching the notebook.
- Equal scores are ordered by customer ID. The review screen receives financial history and risk scores, with recorded outcomes confined to the evaluation calculation.

The model and feature preparation are in `src/demo.py`. The interface is in `app.py`. The notebook remains the record of exploration, cross-validation, model selection and final evaluation.

## Use the demo

1. Set the contact capacity in the sidebar, from 1 to 6,000. The initial value is 500, and the same control applies to both views.
2. Select a row in the ranked table. The first row's history appears initially.
3. Review monthly bill amounts, payments and repayment status. Undocumented codes are labelled explicitly.
4. Open **Final evaluation** to compare the model's top customers with 1,000 equally sized random lists. Counts, precision, recall, and the chart update to your selected capacity without retraining the model.

At the original capacity of 500, the held-out result identifies **347 recorded defaults**. This gives **69.4% precision at 500** and **26.1% recall at 500**. Across 1,000 seeded random lists of 500, the average is **110.12 recorded defaults**, with the middle 95% of counts from **93 to 128**. The notebook preserves this original result. Other app capacities are exploratory comparisons on the same held-out customers, not new independent evaluations; do not use them to retune the model and claim a fresh test result.

The scenario demonstrates prioritisation using historical outcomes. Estimating defaults prevented or money saved would require evidence about the support intervention. The dataset's 2005 cohort also limits conclusions about present-day populations.

## Deploy a demo

The app can run on a Python host that supports Streamlit. For Streamlit Community Cloud, connect the repository and select `app.py` as the entry point. Choose Python 3.12 and place the four lines from `requirements-app.txt` in a file named `requirements.txt` alongside `app.py` in the deployment copy. The current root `requirements.txt` records the larger notebook environment.

The hosted process needs outbound access to UCI when the local CSV is absent. It also needs enough memory to fit the cached demo once on startup. Deployment has to be tested on the chosen host before sharing the public URL.

## Project material

- [Analysis notebook](notebooks/credit_risk.ipynb)
- [Use-case story](project_story.md)
- [UCI source and variable definitions](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients)


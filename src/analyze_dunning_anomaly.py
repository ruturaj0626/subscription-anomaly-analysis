import os
import pandas as pd

def run_dunning_analysis(data_path):
    # 1. Load Data
    if not os.path.exists(data_path):
        print(f"Error: File not found at {data_path}")
        return

    df = pd.read_csv(data_path, low_memory=False)

    # 2. Clean Currency Columns
    currency_cols = ["cart_value", "total_spent", "aov", "revenue_at_risk"]
    for col in currency_cols:
        if col in df.columns:
            df[col] = (
                df[col]
                .astype(str)
                .str.replace("$", "", regex=False)
                .str.replace(",", "", regex=False)
            )
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0.0)

    # 3. Clean Attempts and Dates
    df["failed_billing_attempts"] = pd.to_numeric(
        df["failed_billing_attempts"], errors="coerce"
    ).fillna(0)
    df["created_date"] = pd.to_datetime(df["created_date"], errors="coerce")
    df["cancelled_date"] = pd.to_datetime(df["cancelled_date"], errors="coerce")

    # 4. Isolate Core Bug Cohort (>3 Failed Retries & Uncancelled)
    fix_date = pd.to_datetime("2026-02-20")
    stuck_cohort = df[
        (df["failed_billing_attempts"] > 3) & (df["cancelled_date"].isna())
    ].copy()

    # 5. Calculate Tenure
    stuck_cohort["tenure_days"] = (fix_date - stuck_cohort["created_date"]).dt.days
    stuck_cohort["tenure_years"] = (stuck_cohort["tenure_days"] / 365.25).round(1)

    # 6. Executive Output
    print("=" * 60)
    print("STAYAI SILENT DUNNING ANALYSIS: UNRESOLVED ACTIVE COHORT")
    print("=" * 60)
    print(f"Total Active/Paused Subscriptions Stuck: {len(stuck_cohort)}")
    print(f"Direct Monthly Cart Revenue Trapped:    ${stuck_cohort['cart_value'].sum():,.2f}")
    print(f"Average Account Tenure:                 {stuck_cohort['tenure_years'].mean():.1f} Years")
    print("-" * 60)

    print("\n--- STATUS BREAKDOWN ---")
    print(stuck_cohort["status"].value_counts())

    print("\n--- RETRY ATTEMPTS BREAKDOWN ---")
    print(stuck_cohort["failed_billing_attempts"].value_counts().sort_index())

if __name__ == "__main__":
    # Get the directory where this script file lives (d:\Prod\New folder\src)
    script_dir = os.path.dirname(os.path.abspath(__file__))

    # Go up one level to root (d:\Prod\New folder) then into data/sample_subscription_data.csv
    sample_path = os.path.abspath(
        os.path.join(script_dir, "..", "data", "sample_subscription_data.csv")
    )

    run_dunning_analysis(sample_path)

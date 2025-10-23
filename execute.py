import json

import pandas as pd

def main():
    # Read the data
    df = pd.read_excel("data.xlsx")

    # Compute revenue
    df["revenue"] = df["price"] * df["quantity"]

    # Group by region
    revenue_by_region = df.groupby("region")["revenue"].sum()

    # Save the results
    result = {
        "revenue": revenue_by_region.to_dict()
    }

    # Print the results
    print(json.dumps(result, indent=4))

if __name__ == "__main__":
    main()

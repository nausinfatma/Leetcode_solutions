import pandas as pd

def average_selling_price(prices: pd.DataFrame, units_sold: pd.DataFrame) -> pd.DataFrame:
    
    df = prices.merge(units_sold, on="product_id", how="left")

    valid = (
        (df["purchase_date"] >= df["start_date"]) &
        (df["purchase_date"] <= df["end_date"])
    )

    df["revenue"] = (df["price"] * df["units"]).where(valid, 0)
    df["units"] = df["units"].where(valid, 0)

    result = df.groupby("product_id").agg(
        revenue=("revenue", "sum"),
        units=("units", "sum")
    ).reset_index()

    result["average_price"] = (
        result["revenue"] / result["units"]
    ).fillna(0).round(2)

    return result[["product_id", "average_price"]]
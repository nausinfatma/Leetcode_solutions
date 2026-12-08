import pandas as pd

def sales_analysis(product: pd.DataFrame, sales: pd.DataFrame) -> pd.DataFrame:
    
    merged = sales.merge(product, on="product_id")

    new = merged.groupby("product_id").filter(
        lambda x: (
            (x["sale_date"] >= "2019-01-01") &
            (x["sale_date"] <= "2019-03-31")
        ).all()
    )

    ans = new[["product_id", "product_name"]]

    return ans.drop_duplicates()
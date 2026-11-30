import pandas as pd

def find_customers(customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    ans = []

    for _, x in customers.iterrows():

        if x["id"] not in orders["customerId"].values:
            ans.append(x["name"])

    return pd.DataFrame({"Customers": ans})
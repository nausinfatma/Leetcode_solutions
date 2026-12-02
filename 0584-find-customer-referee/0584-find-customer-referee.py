import pandas as pd

def find_customer_referee(customer: pd.DataFrame) -> pd.DataFrame:
    
    ans = []

    for _, x in customer.iterrows():

        if pd.isna(x["referee_id"]) or x["referee_id"] != 2:
            ans.append(x["name"])

    return pd.DataFrame({"name" : ans})
        
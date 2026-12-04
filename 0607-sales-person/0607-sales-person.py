import pandas as pd

def sales_person(sales_person: pd.DataFrame, company: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    
    red = company.loc[company["name"] == "RED", "com_id"]
    
    red_seller = orders[orders["com_id"].isin(red)]

    ans = sales_person[~sales_person["sales_id"].isin(red_seller["sales_id"])]

    return ans[["name"]]
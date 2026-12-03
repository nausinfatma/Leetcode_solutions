import pandas as pd
from collections import defaultdict

def largest_orders(orders: pd.DataFrame) -> pd.DataFrame:
    
    d = defaultdict(int)

    for _, x in orders.iterrows():

        d[x["customer_number"]] += 1

    highest_key = max(d, key=d.get)

    return pd.DataFrame({"customer_number" : [highest_key]})


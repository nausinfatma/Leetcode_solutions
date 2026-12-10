import pandas as pd

def reformat_table(department: pd.DataFrame) -> pd.DataFrame:
    
    ans = department.pivot(
        index="id",
        columns="month",
        values="revenue"
    )

    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

    ans = ans.reindex(columns=months)
    ans.columns = [m + "_Revenue" for m in ans.columns]

    return ans.reset_index()
import pandas as pd

def find_employees(employee: pd.DataFrame) -> pd.DataFrame:
    
    ans = []

    for _, x in employee.iterrows():

        if pd.notna(x["managerId"]):

            manager = employee[employee["id"] == x["managerId"]]

            if not manager.empty:
                if x["salary"] > manager.iloc[0]["salary"]:
                    ans.append(x["name"])

    return pd.DataFrame({"Employee": ans})